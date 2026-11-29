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
