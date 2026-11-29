from src.structured_parser import StructuredParser
from src.embeddings import EmbeddingClient
from src.database import DatabaseClient


def main():
    parser = StructuredParser()
    db = DatabaseClient()
    embeddings = EmbeddingClient()

    sections = parser.parse_secondary_requirements(
        "data/raw/order_130.html"
    )

    chunks = []

    for section in sections:
        metadata = {
            "order_number": "130",
            "document_date": "2020-04-06",
            "title": "Обязательные документы педагогов",
            "source_url": "https://old.adilet.zan.kz/rus/docs/V2000020317",
            "language": "ru",
            "chunk_index": 100000 + section["section"],
            "appendix": section["appendix"],
            "section": section["section"],
            "role": section["role"],
            "education_level": section["education_level"],
            "document_type": section["document_type"],
            "chunking_strategy": "structured"
        }

        content = (
            "Приказ №130 от 06.04.2020.\n"
            f"Приложение №{section['appendix']}.\n"
            f"Категория: {section['role']}.\n\n"
            f"{section['content']}"
        )

        chunks.append({
            "content": content,
            "metadata": metadata
        })

    vectors = embeddings.embed_batch(
        [chunk["content"] for chunk in chunks]
    )

    if len(vectors) != len(chunks):
        raise RuntimeError("Embedding count mismatch")

    for chunk, vector in zip(chunks, vectors):
        chunk["embedding"] = vector

    db.insert_batch(chunks)

    print("Structured chunks indexed:", len(chunks))
    print("Total chunks in database:", db.count())


if __name__ == "__main__":
    main()
