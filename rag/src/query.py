import re


ABBREVIATIONS = {
    "КСП": "краткосрочный (поурочный) план",
    "КТП": "календарно-тематический план",
    "СОР": "суммативное оценивание за раздел",
    "СОЧ": "суммативное оценивание за четверть",
    "ООП": "особые образовательные потребности",
    "ТУП": "типовой учебный план",
    "НОБД": "Национальная образовательная база данных",
    "ЭЦП": "электронная цифровая подпись"
}


def expand_query(question: str) -> str:
    expanded = question

    for abbreviation, meaning in ABBREVIATIONS.items():
        expanded = re.sub(
            rf"\b{abbreviation}\b",
            f"{abbreviation} ({meaning})",
            expanded,
            flags=re.IGNORECASE
        )

    return expanded


ROLE_PATTERNS = {
    "Классный руководитель":
        r"классн\w*\s+руководител\w*",

    "Социальный педагог":
        r"социальн\w*\s+педагог\w*",

    "Педагог-психолог":
        r"психолог\w*",

    "Педагоги всех учебных предметов":
        r"учител\w*|предметник\w*"
}


def detect_role(question: str) -> str | None:
    matches = [
        role
        for role, pattern in ROLE_PATTERNS.items()
        if re.search(pattern, question, re.IGNORECASE)
    ]

    if len(matches) == 1:
        return matches[0]

    return None
