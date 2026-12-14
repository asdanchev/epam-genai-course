import unittest

from src.query import (
    detect_role,
    detect_roles,
    expand_query,
    ROLE_PATTERNS,
)


class TestQueryRouting(unittest.TestCase):

    def test_teacher(self):
        self.assertEqual(
            detect_role("Документы учителя школы"),
            "Педагоги всех учебных предметов",
        )

    def test_class_teacher(self):
        self.assertEqual(
            detect_role("Документы классного руководителя"),
            "Классный руководитель",
        )

    def test_social_teacher(self):
        self.assertEqual(
            detect_role("Обязанности соцпедагога"),
            "Социальный педагог",
        )

    def test_psychologist(self):
        self.assertEqual(
            detect_role("Журнал школьного психолога"),
            "Педагог-психолог",
        )

    def test_director(self):
        self.assertEqual(
            detect_role("Что утверждает директор школы?"),
            "Руководитель (директор)",
        )

    def test_deputy(self):
        roles = detect_roles(
            "Документы заместителя директора"
        )
        self.assertEqual(len(roles), 1)
        self.assertTrue(
            roles[0].startswith("Заместитель")
        )

    def test_pmpc_abbreviation(self):
        self.assertEqual(
            detect_role("Документы специалистов ПМПК"),
            "В психолого-медико-педагогической консультации",
        )

    def test_pmpc_full_name(self):
        self.assertEqual(
            detect_role(
                "Документы психолого-медико-"
                "педагогической консультации"
            ),
            "В психолого-медико-педагогической консультации",
        )

    def test_correction_center(self):
        roles = detect_roles(
            "Документы кабинета "
            "психолого-педагогической коррекции"
        )
        self.assertEqual(len(roles), 1)
        self.assertIn("коррекции", roles[0])

    def test_rehabilitation_center(self):
        roles = detect_roles(
            "Документы реабилитационного центра"
        )
        self.assertEqual(len(roles), 1)
        self.assertIn("реабилитационных", roles[0])

    def test_autism_center(self):
        self.assertEqual(
            detect_role("Документы аутизм-центров"),
            "В аутизм-центрах специалисты",
        )

    def test_multiple_roles(self):
        roles = detect_roles(
            "Что составляет заместитель директора "
            "и что утверждает директор?"
        )
        self.assertEqual(len(roles), 2)
        self.assertIn(
            "Руководитель (директор)", roles
        )

    def test_unknown_role(self):
        self.assertEqual(
            detect_roles("Какая столица Франции?"),
            [],
        )

    def test_abbreviation_expansion(self):
        expanded = expand_query("Документы ПМПК и ВШК")

        self.assertIn(
            "психолого-медико-педагогическая консультация",
            expanded,
        )
        self.assertIn(
            "внутришкольный контроль",
            expanded,
        )

    def test_all_roles_supported(self):
        self.assertEqual(len(ROLE_PATTERNS), 9)


if __name__ == "__main__":
    unittest.main()
