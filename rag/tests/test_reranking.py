import unittest

from src.ranking import rerank_hybrid_candidates


def document(document_id, similarity, role=None):
    return {
        "id": document_id,
        "similarity": similarity,
        "metadata": {"role": role},
    }


class TestHybridReranking(unittest.TestCase):

    def test_empty_candidates(self):
        self.assertEqual(
            rerank_hybrid_candidates({}, {}, []),
            [],
        )

    def test_reject_irrelevant_query(self):
        candidates = {
            1: document(1, 0.15),
            2: document(2, 0.24),
        }

        result = rerank_hybrid_candidates(
            candidates,
            {1: 0.08, 2: 0.07},
            [],
        )

        self.assertEqual(result, [])

    def test_accept_relevant_query(self):
        candidates = {
            1: document(1, 0.65),
        }

        result = rerank_hybrid_candidates(
            candidates,
            {1: 0.05},
            [],
        )

        self.assertEqual(len(result), 1)

    def test_threshold_boundary(self):
        candidates = {
            1: document(1, 0.30),
        }

        result = rerank_hybrid_candidates(
            candidates,
            {1: 0.05},
            [],
        )

        self.assertEqual(len(result), 1)

    def test_role_bonus(self):
        candidates = {
            1: document(1, 0.60),
            2: document(2, 0.58, "teacher"),
        }

        result = rerank_hybrid_candidates(
            candidates,
            {1: 0.050, 2: 0.045},
            ["teacher"],
        )

        self.assertEqual(result[0]["id"], 2)

    def test_no_hard_role_filter(self):
        candidates = {
            1: document(1, 0.60, "teacher"),
            2: document(2, 0.55),
        }

        result = rerank_hybrid_candidates(
            candidates,
            {1: 0.05, 2: 0.04},
            ["teacher"],
        )

        self.assertEqual(len(result), 2)

    def test_similarity_tie_breaker(self):
        candidates = {
            1: document(1, 0.55),
            2: document(2, 0.65),
        }

        result = rerank_hybrid_candidates(
            candidates,
            {1: 0.05, 2: 0.05},
            [],
        )

        self.assertEqual(result[0]["id"], 2)

    def test_top_k(self):
        candidates = {
            i: document(i, 0.60)
            for i in range(1, 11)
        }

        result = rerank_hybrid_candidates(
            candidates,
            {i: 1 / (10 + i) for i in candidates},
            [],
            top_k=5,
        )

        self.assertEqual(len(result), 5)


if __name__ == "__main__":
    unittest.main()
