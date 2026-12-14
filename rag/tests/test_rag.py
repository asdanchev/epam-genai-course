import unittest

from unittest.mock import Mock

from src.rag import RAGEngine


class TestRAGEngine(unittest.TestCase):

    def setUp(self):
        self.engine = RAGEngine.__new__(RAGEngine)
        self.engine.retrieve = Mock()
        self.engine.llm = Mock()

    def test_rejected_query_skips_generation(self):
        self.engine.retrieve.return_value = []

        result = self.engine.ask(
            "Какая столица Франции?"
        )

        self.assertEqual(result["sources"], [])
        self.assertEqual(
            result["answer"],
            "No relevant documents found.",
        )

        self.engine.llm.generate.assert_not_called()

    def test_empty_question(self):
        with self.assertRaises(ValueError):
            self.engine.ask("   ")

        self.engine.retrieve.assert_not_called()
        self.engine.llm.generate.assert_not_called()

    def test_accepted_query_generates_answer(self):
        documents = [
            {
                "id": 1,
                "content": "Relevant regulatory evidence.",
                "similarity": 0.65,
                "metadata": {
                    "title": "Order 130",
                    "order_number": "130",
                    "document_date": "2020-04-06",
                    "source_url": "https://example.com",
                },
            }
        ]

        self.engine.retrieve.return_value = documents
        self.engine.llm.generate.return_value = (
            "Grounded answer."
        )

        result = self.engine.ask(
            "Какие документы ведет учитель?"
        )

        self.assertEqual(
            result["answer"],
            "Grounded answer.",
        )

        self.assertEqual(
            result["sources"],
            documents,
        )

        self.engine.llm.generate.assert_called_once()

        context = self.engine.llm.generate.call_args.args[1]

        self.assertIn("Source [1]", context)
        self.assertIn(
            "Relevant regulatory evidence.",
            context,
        )


if __name__ == "__main__":
    unittest.main()
