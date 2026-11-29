import argparse
from pathlib import Path

from src.chunker import TextChunker
from src.embeddings import EmbeddingClient
from src.database import DatabaseClient


DOCUMENTS = {
    "130": {
        "title": "Обязательные документы педагогов",
        "source_url": "https://old.adilet.zan.kz/rus/docs/V2000020317"
    },
    "399": {
        "title": "Типовые учебные программы",
        "source_url": "https://old.adilet.zan.kz/rus/docs/V2200029767"
    },
    "500": {
        "title": "Типовые учебные планы",
        "source_url": "https://old.adilet.zan.kz/rus/docs/V1200008170"
    }
}


def ingest(order_number, limit=None):
    db = DatabaseClient()
    embeddings = EmbeddingClient()
    chunker = TextChunker()

    path = Path("data/processed") / f"order_{order_number}.txt"

    text = path.read_text(encoding="utf-8")
    chunks = chunker.split(text)

    if limit is not None:
        chunks = chunks[:limit]

    document = DOCUMENTS[order_number]

    print(f"Processing Order No. {order_number}")
    print(f"Total chunks: {len(chunks)}")

    for index, chunk in enumerate(chunks, start=1):
        metadata = {
            "order_number": order_number,
            "title": document["title"],
            "source_url": document["source_url"],
            "language": "ru",
            "chunk_index": index
        }

        content = (
            f"Приказ №{order_number}. "
            f"{document['title']}\n\n{chunk}"
        )

        with db.connect() as conn:
            exists = conn.execute(
                """
                SELECT 1 FROM document_chunks
                WHERE metadata->>'order_number' = %s
                AND metadata->>'chunk_index' = %s
                """,
                (order_number, str(index))
            ).fetchone()

        if exists:
            print(f"[{index}/{len(chunks)}] Already indexed")
            continue

        vector = embeddings.embed(content)

        db.insert_chunk(
            content,
            metadata,
            vector
        )

        print(f"[{index}/{len(chunks)}] Indexed")

    print("Total chunks in database:", db.count())


if __name__ == "__main__":
    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--order",
        choices=DOCUMENTS.keys(),
        required=True
    )

    parser.add_argument("--limit", type=int)

    args = parser.parse_args()

    ingest(args.order, args.limit)
