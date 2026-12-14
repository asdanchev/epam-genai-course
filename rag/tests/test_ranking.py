import unittest

from src.ranking import reciprocal_rank_fusion


class TestReciprocalRankFusion(unittest.TestCase):

    def test_single_ranking(self):
        scores = reciprocal_rank_fusion(
            [["A", "B", "C"]]
        )

        self.assertGreater(scores["A"], scores["B"])
        self.assertGreater(scores["B"], scores["C"])

    def test_shared_document(self):
        scores = reciprocal_rank_fusion(
            [["A", "B"], ["C", "B"]]
        )

        self.assertGreater(scores["B"], scores["A"])
        self.assertGreater(scores["B"], scores["C"])

    def test_weighted_rankings(self):
        scores = reciprocal_rank_fusion(
            [["A"], ["B"]],
            weights=[0.6, 0.4],
        )

        self.assertGreater(scores["A"], scores["B"])

    def test_empty_ranking(self):
        scores = reciprocal_rank_fusion(
            [[], ["A"]]
        )

        self.assertAlmostEqual(
            scores["A"], 1 / 61
        )

    def test_duplicate_document(self):
        scores = reciprocal_rank_fusion(
            [["A", "A"]]
        )

        self.assertAlmostEqual(
            scores["A"], 1 / 61
        )

    def test_invalid_weights(self):
        with self.assertRaises(ValueError):
            reciprocal_rank_fusion(
                [["A"], ["B"]],
                weights=[1.0],
            )

    def test_invalid_k(self):
        with self.assertRaises(ValueError):
            reciprocal_rank_fusion(
                [["A"]], k=0
            )


if __name__ == "__main__":
    unittest.main()
