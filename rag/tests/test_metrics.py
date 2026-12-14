import unittest

from evaluation.metrics import (
    evaluate_retrieval,
    relative_improvement,
)


class TestRetrievalMetrics(unittest.TestCase):

    def test_perfect_retrieval(self):
        result = evaluate_retrieval(
            ["A", "B"],
            [["A"], ["B"]],
            k=5,
        )

        self.assertEqual(result["recall"], 1.0)
        self.assertEqual(result["mrr"], 1.0)
        self.assertAlmostEqual(result["precision"], 0.4)
        self.assertTrue(result["complete_evidence"])

    def test_partial_retrieval(self):
        result = evaluate_retrieval(
            ["X", "A"],
            [["A"], ["B"]],
            k=5,
        )

        self.assertEqual(result["recall"], 0.5)
        self.assertEqual(result["mrr"], 0.5)
        self.assertFalse(result["complete_evidence"])

    def test_alternative_evidence(self):
        result = evaluate_retrieval(
            ["A2"],
            [["A1", "A2"]],
            k=5,
        )

        self.assertEqual(result["recall"], 1.0)

    def test_duplicate_evidence(self):
        result = evaluate_retrieval(
            ["A1", "A2"],
            [["A1", "A2"], ["B"]],
            k=5,
        )

        self.assertEqual(result["recall"], 0.5)

    def test_no_relevant_results(self):
        result = evaluate_retrieval(
            ["X", "Y"],
            [["A"]],
            k=5,
        )

        self.assertEqual(result["recall"], 0.0)
        self.assertEqual(result["mrr"], 0.0)
        self.assertEqual(result["precision"], 0.0)

    def test_empty_retrieval(self):
        result = evaluate_retrieval(
            [],
            [["A"]],
            k=5,
        )

        self.assertEqual(result["recall"], 0.0)
        self.assertTrue(result["rejected"])

    def test_out_of_domain_rejected(self):
        result = evaluate_retrieval([], [], k=5)

        self.assertFalse(result["answerable"])
        self.assertIsNone(result["recall"])
        self.assertTrue(result["rejected"])

    def test_out_of_domain_not_rejected(self):
        result = evaluate_retrieval(
            ["X"],
            [],
            k=5,
        )

        self.assertFalse(result["rejected"])

    def test_top_k_limit(self):
        result = evaluate_retrieval(
            ["X", "Y", "A"],
            [["A"]],
            k=2,
        )

        self.assertEqual(result["recall"], 0.0)

    def test_relative_improvement(self):
        self.assertAlmostEqual(
            relative_improvement(0.5, 0.65),
            30.0,
        )

    def test_zero_baseline(self):
        self.assertIsNone(
            relative_improvement(0, 1)
        )


if __name__ == "__main__":
    unittest.main()
