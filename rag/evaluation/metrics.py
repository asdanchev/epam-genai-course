"""Retrieval evaluation metrics for Advanced RAG."""


def chunk_key(document):
    metadata = document["metadata"]

    return (
        f"{metadata['order_number']}:"
        f"{metadata.get('chunking_strategy', 'regular')}:"
        f"{metadata['chunk_index']}"
    )


def evaluate_retrieval(
    retrieved_keys,
    evidence_groups,
    k=5,
):
    if k <= 0:
        raise ValueError("k must be positive")

    retrieved = list(
        dict.fromkeys(retrieved_keys)
    )[:k]

    retrieved_set = set(retrieved)

    groups = [
        set(group)
        for group in evidence_groups
    ]

    if not groups:
        return {
            "answerable": False,
            "recall": None,
            "mrr": None,
            "precision": None,
            "complete_evidence": None,
            "rejected": not retrieved,
        }

    if any(not group for group in groups):
        raise ValueError("Evidence groups must not be empty")

    relevant = set().union(*groups)

    matched_groups = sum(
        bool(group & retrieved_set)
        for group in groups
    )

    recall = matched_groups / len(groups)

    reciprocal_rank = 0.0

    for rank, key in enumerate(retrieved, start=1):
        if key in relevant:
            reciprocal_rank = 1.0 / rank
            break

    precision = len(
        retrieved_set & relevant
    ) / k

    return {
        "answerable": True,
        "recall": recall,
        "mrr": reciprocal_rank,
        "precision": precision,
        "complete_evidence": recall == 1.0,
        "rejected": not retrieved,
    }


def relative_improvement(baseline, enhanced):
    if baseline == 0:
        return None

    return (
        (enhanced - baseline) / baseline
    ) * 100
