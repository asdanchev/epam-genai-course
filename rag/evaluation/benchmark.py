"""Automated retrieval benchmark for AI Methodologist."""

import argparse
import hashlib
import json
import statistics
import time

from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

from evaluation.metrics import (
    chunk_key,
    evaluate_retrieval,
)
from src.rag import RAGEngine


ROOT = Path(__file__).resolve().parent.parent
DATASET_PATH = ROOT / "evaluation" / "dataset.json"
CORPUS_PATH = ROOT / "evaluation" / "corpus.json"


def file_hash(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load_dataset():
    data = json.loads(
        DATASET_PATH.read_text(encoding="utf-8")
    )

    if isinstance(data, dict):
        data = data["questions"]

    return data


def validate_dataset(questions, corpus):
    keys = {
        item["chunk_key"]
        for item in corpus
    }

    assert len(keys) == len(corpus)
    assert len(questions) == 90
    assert len({
        q["id"] for q in questions
    }) == len(questions)

    for question in questions:
        for group in question["evidence_groups"]:
            assert group, question["id"]

            for key in group:
                assert key in keys, (
                    question["id"], key
                )


def validate_live_corpus(engine, corpus):
    expected = {
        item["chunk_key"]: item["content_sha256"]
        for item in corpus
    }

    with engine.db.connect() as conn:
        rows = conn.execute("""
            SELECT content, metadata
            FROM document_chunks
        """).fetchall()

    actual = {
        chunk_key(row): hashlib.sha256(
            row["content"].encode("utf-8")
        ).hexdigest()
        for row in rows
    }

    if len(rows) != len(expected) or actual != expected:
        raise RuntimeError(
            "Live database differs from corpus snapshot"
        )


def summarize(results):
    answerable = [
        r for r in results
        if r["metrics"]["answerable"]
    ]

    unanswerable = [
        r for r in results
        if not r["metrics"]["answerable"]
    ]

    summary = {
        "total": len(results),
        "answerable": len(answerable),
        "unanswerable": len(unanswerable),
    }

    for name in (
        "recall",
        "mrr",
        "precision",
        "complete_evidence",
    ):
        summary[name] = (
            statistics.mean(
                r["metrics"][name]
                for r in answerable
            )
            if answerable else None
        )

    summary["rejection_rate"] = (
        statistics.mean(
            r["metrics"]["rejected"]
            for r in unanswerable
        )
        if unanswerable else None
    )

    summary["false_rejection_rate"] = (
        statistics.mean(
            r["metrics"]["rejected"]
            for r in answerable
        )
        if answerable else None
    )

    latencies = [
        r["latency_ms"] for r in results
    ]

    summary["mean_latency_ms"] = (
        statistics.mean(latencies)
        if latencies else None
    )

    summary["median_latency_ms"] = (
        statistics.median(latencies)
        if latencies else None
    )

    return summary


def run_benchmark(args):
    questions = load_dataset()

    corpus = json.loads(
        CORPUS_PATH.read_text(encoding="utf-8")
    )

    validate_dataset(questions, corpus)

    if args.split != "all":
        questions = [
            q for q in questions
            if q["split"] == args.split
        ]

    if not questions:
        raise ValueError("No questions selected")

    engine = RAGEngine()

    validate_live_corpus(engine, corpus)

    results = []

    print("Experiment:", args.name)
    print("Dataset split:", args.split)
    print("Questions:", len(questions))
    print("Top K:", args.top_k)
    print("Corpus validation: PASS")
    print("=" * 70)

    for index, question in enumerate(
        questions, start=1
    ):
        started = time.perf_counter()

        documents = engine.retrieve(
            question["question"],
            top_k=args.top_k,
        )

        latency_ms = (
            time.perf_counter() - started
        ) * 1000

        retrieved_keys = [
            chunk_key(doc)
            for doc in documents
        ]

        metrics = evaluate_retrieval(
            retrieved_keys,
            question["evidence_groups"],
            k=args.top_k,
        )

        result = {
            "id": question["id"],
            "question": question["question"],
            "category": question["category"],
            "split": question["split"],
            "evidence_groups": question["evidence_groups"],
            "retrieved_keys": retrieved_keys,
            "similarities": [
                float(doc["similarity"])
                for doc in documents
            ],
            "latency_ms": latency_ms,
            "metrics": metrics,
        }

        results.append(result)

        print(
            f"[{index:03d}/{len(questions)}] "
            f"{question['id']} | "
            f"Recall={metrics['recall']} | "
            f"MRR={metrics['mrr']} | "
            f"{latency_ms:.0f} ms"
        )

    grouped = defaultdict(list)

    for result in results:
        grouped[result["category"]].append(result)

    report = {
        "experiment": args.name,
        "timestamp": datetime.now(
            timezone.utc
        ).isoformat(),
        "split": args.split,
        "top_k": args.top_k,
        "embedding_model": engine.embeddings.model,
        "corpus_sha256": file_hash(CORPUS_PATH),
        "dataset_sha256": file_hash(DATASET_PATH),
        "summary": summarize(results),
        "by_category": {
            category: summarize(items)
            for category, items in grouped.items()
        },
        "results": results,
    }

    output = Path(args.output)
    output.parent.mkdir(
        parents=True, exist_ok=True
    )

    output.write_text(
        json.dumps(
            report,
            ensure_ascii=False,
            indent=2,
        ),
        encoding="utf-8",
    )

    print("\n" + "=" * 70)
    print("BENCHMARK SUMMARY")
    print("=" * 70)

    for name, value in report["summary"].items():
        if isinstance(value, float):
            print(f"{name}: {value:.4f}")
        else:
            print(f"{name}: {value}")

    print("\nResults saved to:", output)


def main():
    parser = argparse.ArgumentParser(
        description="Advanced RAG benchmark"
    )

    parser.add_argument(
        "--name",
        default="baseline",
    )

    parser.add_argument(
        "--split",
        choices=["development", "holdout", "all"],
        default="development",
    )

    parser.add_argument(
        "--top-k",
        type=int,
        default=5,
    )

    parser.add_argument(
        "--output",
        required=True,
    )

    args = parser.parse_args()

    if args.top_k <= 0:
        parser.error("--top-k must be positive")

    run_benchmark(args)


if __name__ == "__main__":
    main()
