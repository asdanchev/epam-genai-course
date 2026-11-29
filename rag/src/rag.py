from src.embeddings import EmbeddingClient
from src.database import DatabaseClient
from src.llm import LLMClient


class RAGEngine:
    def __init__(self):
        self.embeddings = EmbeddingClient()
        self.db = DatabaseClient()
        self.llm = LLMClient()

    def ask(self, question: str, top_k: int = 5):
        if not question.strip():
            raise ValueError("Question must not be empty")

        # Step 1: Generate query embedding
        vector = self.embeddings.embed(question)

        # Step 2: Retrieve relevant documents
        documents = self.db.search(vector, limit=top_k)

        if not documents:
            return {
                "answer": "No relevant documents found.",
                "sources": []
            }

        # Step 3: Build context
        context_parts = []

        for index, doc in enumerate(documents, start=1):
            metadata = doc["metadata"]

            context_parts.append(
                f"Source [{index}]\n"
                f"Order: {metadata['order_number']}\n"
                f"URL: {metadata['source_url']}\n"
                f"Content:\n{doc['content']}"
            )

        context = "\n\n".join(context_parts)

        # Step 4: Generate grounded answer
        answer = self.llm.generate(question, context)

        return {
            "answer": answer,
            "sources": documents
        }
