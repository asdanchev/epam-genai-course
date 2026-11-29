import re
from pathlib import Path

from bs4 import BeautifulSoup


class StructuredParser:
    def parse_secondary_requirements(self, file_path):
        soup = BeautifulSoup(
            Path(file_path).read_bytes(),
            "lxml"
        )

        article = soup.select_one(
            ".container_gamma.text article"
        )

        if article is None:
            raise ValueError("Article not found")

        heading = next(
            (
                tag for tag in article.find_all("h3")
                if "Перечень документов, обязательных "
                   "для ведения педагогами организаций "
                   "среднего и специального образования"
                in tag.get_text(" ", strip=True)
            ),
            None
        )

        if heading is None:
            raise ValueError("Appendix 3 not found")

        sections = []
        general = []
        current = None

        for tag in heading.find_next_siblings():
            text = tag.get_text(" ", strip=True)

            if tag.name == "h3":
                break

            if re.match(
                r"^Приложение\s+4\s+к приказу",
                text
            ):
                break

            if tag.name != "p" or not text:
                continue

            if "note" in tag.get("class", []):
                continue

            match = re.match(r"^(\d+)\.\s+(.+)", text)

            if match:
                if current:
                    sections.append(current)

                current = {
                    "section": int(match.group(1)),
                    "role": match.group(2).rstrip(":"),
                    "paragraphs": [text]
                }

            elif current:
                current["paragraphs"].append(text)

            else:
                general.append(text)

        if current:
            sections.append(current)

        result = []

        for section in sections:
            result.append({
                "appendix": 3,
                "section": section["section"],
                "role": section["role"],
                "education_level": "secondary_special",
                "document_type": "requirements",
                "content": "\n".join(
                    general + section["paragraphs"]
                )
            })

        return result
