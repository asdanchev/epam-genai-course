class TextChunker:
    def __init__(
        self,
        chunk_size=1500,
        overlap=200
    ):
        if not 0 <= overlap < chunk_size:
            raise ValueError("Invalid overlap")

        self.chunk_size = chunk_size
        self.overlap = overlap

    def split(self, text: str) -> list[str]:
        chunks = []
        start = 0

        while start < len(text):
            end = min(
                start + self.chunk_size,
                len(text)
            )

            if end < len(text):
                boundary = text.rfind(
                    "\n",
                    start + self.chunk_size // 2,
                    end
                )

                if boundary != -1:
                    end = boundary

            chunk = text[start:end].strip()

            if chunk:
                chunks.append(chunk)

            if end >= len(text):
                break

            start = end - self.overlap

        return chunks
