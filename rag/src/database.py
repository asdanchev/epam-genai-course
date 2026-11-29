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
