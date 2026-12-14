CREATE EXTENSION IF NOT EXISTS vector;

CREATE TABLE IF NOT EXISTS document_chunks (
    id BIGSERIAL PRIMARY KEY,
    content TEXT NOT NULL,
    metadata JSONB NOT NULL DEFAULT '{}',
    embedding VECTOR(1536) NOT NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

-- Russian full-text search index for hybrid retrieval.
CREATE INDEX IF NOT EXISTS document_chunks_content_fts_idx
ON document_chunks
USING GIN (to_tsvector('russian', content));
