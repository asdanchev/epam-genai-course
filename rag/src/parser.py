from pathlib import Path

from bs4 import BeautifulSoup


class DocumentParser:
    def parse(self, file_path: Path) -> str:
        soup = BeautifulSoup(
            file_path.read_bytes(),
            "lxml"
        )

        article = soup.select_one(
            ".container_gamma.text article"
        )

        if article is None:
            raise ValueError(
                f"Document content not found: {file_path}"
            )

        for tag in article.find_all(
            ["script", "style", "noscript"]
        ):
            tag.decompose()

        return article.get_text(
            separator="\n",
            strip=True
        )
