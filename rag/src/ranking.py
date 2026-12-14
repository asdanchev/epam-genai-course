"""Ranking algorithms for hybrid retrieval."""


def reciprocal_rank_fusion(
    rankings,
    weights=None,
    k=60,
):
    """Combine ranked document lists using weighted RRF."""

    if k <= 0:
        raise ValueError("k must be positive")

    if weights is None:
        weights = [1.0] * len(rankings)

    if len(weights) != len(rankings):
        raise ValueError("Ranking and weight counts differ")

    if any(weight < 0 for weight in weights):
        raise ValueError("Weights must not be negative")

    scores = {}

    for ranking, weight in zip(rankings, weights):
        seen = set()

        for rank, document_id in enumerate(
            ranking, start=1
        ):
            if document_id in seen:
                continue

            seen.add(document_id)

            scores[document_id] = (
                scores.get(document_id, 0.0)
                + weight / (k + rank)
            )

    return scores
