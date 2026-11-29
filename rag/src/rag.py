from src.embeddings import EmbeddingClient
from src.database import DatabaseClient
from src.llm import LLMClient
from src.query import expand_query, detect_role


class RAGEngine:
    def __init__(self):
        self.embeddings = EmbeddingClient()
        self.db = DatabaseClient()
        self.llm = LLMClient()

    def retrieve(self, question, top_k=5):
        expanded = expand_query(question)
        vector = self.embeddings.embed(expanded)

        role = detect_role(question)

        if role:
            filtered = self.db.search_by_role(
                vector,
                role,
                limit=top_k
            )

            if filtered:
                return filtered

        regular = self.db.search(vector, limit=top_k * 2)
        structured = self.db.search_structured(
            vector, limit=top_k
        )

        candidates = {
            doc["id"]: doc
            for doc in regular + structured
        }

        for doc in candidates.values():
            metadata = doc["metadata"]

            boost = (
                0.05
                if metadata.get("chunking_strategy") == "structured"
                else 0.0
            )

            doc["ranking_score"] = doc["similarity"] + boost

        ranked = sorted(
            candidates.values(),
            key=lambda doc: doc["ranking_score"],
            reverse=True
        )

        return ranked[:top_k]

    def ask(self, question: str, top_k: int = 5):
        if not question.strip():
            raise ValueError("Question must not be empty")

        expanded = expand_query(question)
        documents = self.retrieve(question, top_k)

        if not documents:
            return {
                "answer": "No relevant documents found.",
                "sources": []
            }

        context_parts = []

        for index, doc in enumerate(documents, start=1):
            metadata = doc["metadata"]

            context_parts.append(
                f"Source [{index}]\n"
                f"Title: {metadata['title']}\n"
                f"Order: {metadata['order_number']}\n"
                f"Date: {metadata['document_date']}\n"
                f"Appendix: {metadata.get('appendix', 'Unknown')}\n"
                f"Section: {metadata.get('section', 'Unknown')}\n"
                f"Role: {metadata.get('role', 'Unknown')}\n"
                f"URL: {metadata['source_url']}\n"
                f"Content:\n{doc['content']}"
            )

        context = "\n\n".join(context_parts)

        answer = self.llm.generate(expanded, context)

        return {
            "answer": answer,
            "sources": documents
        }
