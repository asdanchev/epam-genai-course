from src.query import detect_roles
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
        if top_k <= 0:
            raise ValueError("top_k must be positive")

        expanded = expand_query(question)
        vector = self.embeddings.embed(expanded)
        roles = detect_roles(question)

        candidate_limit = max(top_k * 4, 20)

        candidates = {}

        for doc in self.db.search(
            vector,
            limit=candidate_limit,
        ):
            candidates[doc["id"]] = doc

        for doc in self.db.search_structured(
            vector,
            limit=candidate_limit,
        ):
            candidates[doc["id"]] = doc

        for role in roles:
            for doc in self.db.search_by_role(
                vector,
                role,
                limit=top_k,
            ):
                candidates[doc["id"]] = doc

        ranked = []

        for doc in candidates.values():
            metadata = doc["metadata"]

            score = float(doc["similarity"])

            if metadata.get("chunking_strategy") == "structured":
                score += 0.02

            if metadata.get("role") in roles:
                score += 0.15

            ranked.append({
                **doc,
                "ranking_score": score,
            })

        ranked.sort(
            key=lambda doc: doc["ranking_score"],
            reverse=True,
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
