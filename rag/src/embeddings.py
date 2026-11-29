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
        if not text.strip():
            raise ValueError("Text must not be empty")

        response = self.client.embeddings.create(
            model=self.model,
            input=text,
            dimensions=self.dimensions
        )

        return response.data[0].embedding
