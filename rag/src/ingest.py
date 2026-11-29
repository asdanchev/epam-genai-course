import argparse
import time
from pathlib import Path

from src.chunker import TextChunker
from src.embeddings import EmbeddingClient
from src.database import DatabaseClient


DOCUMENTS = {
    "130": {
        "title": "Обязательные документы педагогов",
        "date": "2020-04-06",
        "source_url": "https://old.adilet.zan.kz/rus/docs/V2000020317"
    },
    "399": {
        "title": "Типовые учебные программы",
        "date": "2022-09-16",
        "source_url": "https://old.adilet.zan.kz/rus/docs/V2200029767"
    },
    "500": {
        "title": "Типовые учебные планы",
        "date": "2012-11-08",
        "source_url": "https://old.adilet.zan.kz/rus/docs/V1200008170"
    }
}


def ingest(order_number, limit=None, batch_size=50):
    if batch_size < 1:
        raise ValueError("Batch size must be positive")

    started_at = time.monotonic()

    db = DatabaseClient()
    embeddings = EmbeddingClient()
    chunker = TextChunker()

    path = Path("data/processed") / f"order_{order_number}.txt"
    text = path.read_text(encoding="utf-8")
    chunks = chunker.split(text)

    if limit is not None:
        chunks = chunks[:limit]

    document = DOCUMENTS[order_number]

    with db.connect() as conn:
        rows = conn.execute(
            """
            SELECT metadata->>'chunk_index' AS chunk_index
            FROM document_chunks
            WHERE metadata->>'order_number' = %s
            """,
            (order_number,)
        ).fetchall()

    existing = {
        int(row["chunk_index"])
        for row in rows
    }

    pending = []

    for index, chunk in enumerate(chunks, start=1):
        if index in existing:
            continue

        metadata = {
            "order_number": order_number,
            "title": document["title"],
            "document_date": document["date"],
            "source_url": document["source_url"],
            "language": "ru",
            "chunk_index": index
        }

        content = (
            f"Приказ №{order_number} "
            f"от {document['date']}. "
            f"{document['title']}\n\n{chunk}"
        )

        pending.append({
            "content": content,
            "metadata": metadata
        })

    print(f"Order No. {order_number}")
    print(f"Total chunks: {len(chunks)}")
    print(f"Pending chunks: {len(pending)}")
    print(f"Batch size: {batch_size}")

    for start in range(0, len(pending), batch_size):
        batch = pending[start:start + batch_size]

        vectors = embeddings.embed_batch(
            [item["content"] for item in batch]
        )

        if len(vectors) != len(batch):
            raise RuntimeError("Embedding count mismatch")

        for item, vector in zip(batch, vectors):
            item["embedding"] = vector

        db.insert_batch(batch)

        processed = start + len(batch)

        print(f"[{processed}/{len(pending)}] Indexed")

    elapsed = time.monotonic() - started_at

    print(f"Elapsed: {elapsed:.2f} seconds")
    print("Total chunks in database:", db.count())


if __name__ == "__main__":
    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--order",
        choices=DOCUMENTS.keys(),
        required=True
    )

    parser.add_argument("--limit", type=int)
    parser.add_argument("--batch-size", type=int, default=50)

    args = parser.parse_args()

    ingest(
        args.order,
        args.limit,
        args.batch_size
    )
