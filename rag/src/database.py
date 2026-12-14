import os

import psycopg
import numpy as np

from dotenv import load_dotenv
from pgvector.psycopg import register_vector
from psycopg.types.json import Jsonb
from psycopg.rows import dict_row

load_dotenv()


class DatabaseClient:
    def connect(self):
        conn = psycopg.connect(
            dbname=os.environ["POSTGRES_DB"],
            user=os.environ["POSTGRES_USER"],
            password=os.environ["POSTGRES_PASSWORD"],
            host=os.getenv("POSTGRES_HOST", "localhost"),
            port=os.getenv("POSTGRES_PORT", "5433"),
            row_factory=dict_row
        )

        register_vector(conn)
        return conn

    def insert_chunk(self, content, metadata, embedding):
        with self.connect() as conn:
            conn.execute(
                """
                INSERT INTO document_chunks
                    (content, metadata, embedding)
                VALUES (%s, %s, %s)
                """,
                (
                    content,
                    Jsonb(metadata),
                    np.array(embedding, dtype=np.float32)
                )
            )

    def search(self, embedding, limit=5):
        vector = np.array(embedding, dtype=np.float32)

        with self.connect() as conn:
            return conn.execute(
                """
                SELECT id, content, metadata,
                    1 - (embedding <=> %s) AS similarity
                FROM document_chunks
                ORDER BY embedding <=> %s
                LIMIT %s
                """,
                (vector, vector, limit)
            ).fetchall()

    def count(self):
        with self.connect() as conn:
            result = conn.execute(
                "SELECT COUNT(*) AS total FROM document_chunks"
            ).fetchone()

            return result["total"]

    def insert_batch(self, chunks):
        if not chunks:
            return

        rows = [
            (
                chunk["content"],
                Jsonb(chunk["metadata"]),
                np.array(
                    chunk["embedding"],
                    dtype=np.float32
                )
            )
            for chunk in chunks
        ]

        with self.connect() as conn:
            with conn.cursor() as cursor:
                cursor.executemany(
                    """
                    INSERT INTO document_chunks
                        (content, metadata, embedding)
                    VALUES (%s, %s, %s)
                    """,
                    rows
                )

    def search_structured(self, embedding, limit=5):
        vector = np.array(embedding, dtype=np.float32)

        with self.connect() as conn:
            return conn.execute(
                """
                SELECT id, content, metadata,
                    1 - (embedding <=> %s) AS similarity
                FROM document_chunks
                WHERE metadata->>'chunking_strategy' = 'structured'
                ORDER BY embedding <=> %s
                LIMIT %s
                """,
                (vector, vector, limit)
            ).fetchall()

    def search_by_role(self, embedding, role, limit=5):
        vector = np.array(embedding, dtype=np.float32)

        with self.connect() as conn:
            return conn.execute(
                """
                SELECT id, content, metadata,
                    1 - (embedding <=> %s) AS similarity
                FROM document_chunks
                WHERE metadata->>'chunking_strategy' = 'structured'
                  AND metadata->>'role' = %s
                ORDER BY embedding <=> %s
                LIMIT %s
                """,
                (vector, role, vector, limit)
            ).fetchall()

    def search_lexical(self, query, limit=20):
        """Retrieve documents using Russian full-text search."""

        with self.connect() as conn:
            rows = conn.execute("""
                WITH search_query AS (
                    SELECT
                        plainto_tsquery(
                            'russian', %s
                        ) AS strict_query,
                        (
                            SELECT string_agg(
                                quote_literal(lexeme),
                                ' | '
                            )::tsquery
                            FROM unnest(
                                tsvector_to_array(
                                    to_tsvector('russian', %s)
                                )
                            ) AS terms(lexeme)
                        ) AS relaxed_query
                )
                SELECT
                    d.id,
                    d.content,
                    d.metadata,
                    ts_rank_cd(
                        to_tsvector('russian', d.content),
                        q.relaxed_query,
                        32
                    ) AS lexical_score,
                    (
                        to_tsvector('russian', d.content)
                        @@ q.strict_query
                    ) AS strict_match
                FROM document_chunks d
                CROSS JOIN search_query q
                WHERE
                    to_tsvector('russian', d.content)
                    @@ q.relaxed_query
                ORDER BY
                    strict_match DESC,
                    lexical_score DESC,
                    d.id
                LIMIT %s
            """, (query, query, limit)).fetchall()

        return rows

    def search_lexical_weighted(self, query, limit=20):
        """Lexical retrieval with IDF-weighted term matching."""

        with self.connect() as conn:
            rows = conn.execute("""
                WITH query_terms AS (
                    SELECT DISTINCT lexeme
                    FROM unnest(
                        tsvector_to_array(
                            to_tsvector('russian', %s)
                        )
                    ) AS terms(lexeme)
                ),
                documents AS MATERIALIZED (
                    SELECT
                        id,
                        to_tsvector(
                            'russian', content
                        ) AS terms
                    FROM document_chunks
                ),
                corpus_size AS (
                    SELECT count(*) AS total
                    FROM documents
                ),
                term_weights AS (
                    SELECT
                        qt.lexeme,
                        ln(
                            (cs.total + 1.0) /
                            (count(d.id) + 1.0)
                        ) + 1.0 AS weight
                    FROM query_terms qt
                    CROSS JOIN corpus_size cs
                    LEFT JOIN documents d
                        ON d.terms @@
                        quote_literal(qt.lexeme)::tsquery
                    GROUP BY qt.lexeme, cs.total
                    HAVING count(d.id) > 0
                ),
                scores AS (
                    SELECT
                        d.id,
                        sum(tw.weight) AS matched_weight,
                        count(*) AS matched_terms
                    FROM documents d
                    JOIN term_weights tw
                        ON d.terms @@
                        quote_literal(tw.lexeme)::tsquery
                    GROUP BY d.id
                )
                SELECT
                    d.id,
                    d.content,
                    d.metadata,
                    s.matched_weight /
                        NULLIF(
                            (SELECT sum(weight)
                             FROM term_weights),
                            0
                        ) AS lexical_score,
                    s.matched_terms
                FROM scores s
                JOIN document_chunks d
                    ON d.id = s.id
                ORDER BY
                    lexical_score DESC,
                    matched_terms DESC,
                    d.id
                LIMIT %s
            """, (query, limit)).fetchall()

        return rows
