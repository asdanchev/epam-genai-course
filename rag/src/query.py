"""Domain-specific query expansion and role detection."""

import re


ABBREVIATIONS = {
    "КСП": "краткосрочный (поурочный) план",
    "КТП": "календарно-тематический план",
    "СОР": "суммативное оценивание за раздел",
    "СОЧ": "суммативное оценивание за четверть",
    "ООП": "особые образовательные потребности",
    "ТУП": "типовой учебный план",
    "НОБД": "Национальная образовательная база данных",
    "ЭЦП": "электронная цифровая подпись",
    "ПМПК": "психолого-медико-педагогическая консультация",
    "КППК": "кабинет психолого-педагогической коррекции",
    "ВШК": "внутришкольный контроль",
    "РУП": "рабочий учебный план",
    "ТиПО": "техническое и профессиональное образование",
    "ОД": "организованная деятельность",
}


ROLE_PATTERNS = {
    "В психолого-медико-педагогической консультации": (
        r"\bпмпк\b|"
        r"психолого[-\s]+медико[-\s]+педагогическ"
        r"\w*\s+консультац\w*"
    ),

    "В кабинетах психолого-педагогической коррекции "
    "и реабилитационных центрах специалисты": (
        r"\bкппк\b|"
        r"психолого[-\s]+педагогическ\w*\s+коррекц\w*|"
        r"реабилитационн\w*\s+центр\w*"
    ),

    "В аутизм-центрах специалисты": (
        r"аутизм[-\s]*центр\w*|"
        r"центр\w*\s+аутизм\w*"
    ),

    "Заместитель руководителя (директора) по направлениям "
    "деятельности (учебной, воспитательной, "
    "по профильному обучению, по цифровым технологиям)": (
        r"заместител\w*\s+(?:директор|руководител)\w*|"
        r"\bзавуч\w*\b|"
        r"\bзамдиректор\w*\b|"
        r"\bзам\.?\s+директор\w*"
    ),

    "Классный руководитель": (
        r"классн\w*\s+руководител\w*|"
        r"классн\w*\s+руководств\w*|"
        r"\bклассрук\w*\b"
    ),

    "Социальный педагог": (
        r"социальн\w*\s+педагог\w*|"
        r"\bсоцпедагог\w*\b"
    ),

    "Педагог-психолог": (
        r"\bпедагог\w*[-\s]+психолог\w*\b|"
        r"\bпсихолог\w*\b"
    ),

    "Руководитель (директор)": (
        r"\bдиректор\w*\b|"
        r"\bруководител\w*\s+"
        r"(?:школ|организац)\w*"
    ),

    "Педагоги всех учебных предметов": (
        r"\bучител\w*\b|"
        r"\bпредметник\w*\b|"
        r"педагог\w*\s+всех\s+учебных\s+предметов"
    ),
}


def expand_query(question: str) -> str:
    expanded = question

    for abbreviation, meaning in ABBREVIATIONS.items():
        expanded = re.sub(
            rf"\b{re.escape(abbreviation)}\b",
            lambda match: f"{match.group(0)} ({meaning})",
            expanded,
            flags=re.IGNORECASE,
        )

    return expanded


def detect_roles(question: str) -> list[str]:
    remaining = question
    roles = []

    for role, pattern in ROLE_PATTERNS.items():
        if re.search(pattern, remaining, re.IGNORECASE):
            roles.append(role)

            # Prevent overlapping role matches.
            remaining = re.sub(
                pattern,
                " ",
                remaining,
                flags=re.IGNORECASE,
            )

    return roles


def detect_role(question: str) -> str | None:
    """Backward-compatible single-role detection."""
    roles = detect_roles(question)

    return roles[0] if len(roles) == 1 else None
