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


MIN_QUERY_SIMILARITY = 0.30
ROLE_MATCH_BONUS = 0.015
HYBRID_RRF_K = 10


def rerank_hybrid_candidates(
    candidates,
    fusion_scores,
    roles,
    top_k=5,
):
    """Apply relevance gating and role-aware reranking."""

    if top_k <= 0:
        raise ValueError("top_k must be positive")

    if not candidates:
        return []

    max_similarity = max(
        float(doc["similarity"])
        for doc in candidates.values()
    )

    # Reject queries with insufficient semantic evidence.
    if max_similarity < MIN_QUERY_SIMILARITY:
        return []

    ranked = []

    for document_id, doc in candidates.items():
        score = fusion_scores[document_id]

        if doc["metadata"].get("role") in roles:
            score += ROLE_MATCH_BONUS

        ranked.append({
            **doc,
            "ranking_score": score,
        })

    ranked.sort(
        key=lambda doc: (
            -doc["ranking_score"],
            -float(doc["similarity"]),
            doc["id"],
        )
    )

    return ranked[:top_k]
