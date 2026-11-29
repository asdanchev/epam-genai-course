import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()


class EmbeddingClient:
    def __init__(self):
        self.client = OpenAI(
            api_key=os.environ["OPENAI_API_KEY"]
        )
        self.model = os.getenv(
            "EMBEDDING_MODEL",
            "text-embedding-3-small"
        )
        self.dimensions = int(
            os.getenv("EMBEDDING_DIMENSIONS", "1536")
        )

    def embed(self, text: str) -> list[float]:
        return self.embed_batch([text])[0]

    def embed_batch(
        self, texts: list[str]
    ) -> list[list[float]]:

        if not texts:
            return []

        if any(not text.strip() for text in texts):
            raise ValueError("Text must not be empty")

        response = self.client.embeddings.create(
            model=self.model,
            input=texts,
            dimensions=self.dimensions
        )

        return [
            item.embedding
            for item in sorted(
                response.data,
                key=lambda item: item.index
            )
        ]
