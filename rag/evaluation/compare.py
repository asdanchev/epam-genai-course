"""Compare baseline and final retrieval experiments."""

import json
import statistics

from pathlib import Path

from evaluation.metrics import relative_improvement


ROOT = Path(__file__).resolve().parent.parent
RESULTS = ROOT / "results"

EXPERIMENTS = {
    "development": {
        "baseline": [
            "baseline_dev_k5.json",
            "stability_baseline_development_run2.json",
            "stability_baseline_development_run3.json",
        ],
        "final": [
            "enhanced_v24_dev_k5.json",
            "stability_final_development_run2.json",
            "stability_final_development_run3.json",
        ],
    },
    "holdout": {
        "baseline": [
            "baseline_holdout_k5.json",
            "stability_baseline_holdout_run2.json",
            "stability_baseline_holdout_run3.json",
        ],
        "final": [
            "final_holdout_k5.json",
            "stability_final_holdout_run2.json",
            "stability_final_holdout_run3.json",
        ],
    },
}

METRICS = [
    "recall",
    "mrr",
    "precision",
    "complete_evidence",
    "rejection_rate",
    "false_rejection_rate",
    "mean_latency_ms",
    "median_latency_ms",
]


def load_report(filename):
    return json.loads(
        (RESULTS / filename).read_text(
            encoding="utf-8"
        )
    )


def describe(values):
    return {
        "mean": statistics.mean(values),
        "std": statistics.stdev(values),
        "min": min(values),
        "max": max(values),
        "range": max(values) - min(values),
        "runs": len(values),
    }


def validate_experiments(reports):
    reference = reports[0]

    for report in reports[1:]:
        for field in (
            "dataset_sha256",
            "corpus_sha256",
            "embedding_model",
            "top_k",
            "split",
        ):
            if report[field] != reference[field]:
                raise ValueError(
                    f"Inconsistent experiment: {field}"
                )

        expected_questions = [
            row["id"] for row in reference["results"]
        ]

        actual_questions = [
            row["id"] for row in report["results"]
        ]

        if expected_questions != actual_questions:
            raise ValueError(
                "Experiment question sets differ"
            )


def compare_split(split, configuration):
    baseline = [
        load_report(name)
        for name in configuration["baseline"]
    ]

    final = [
        load_report(name)
        for name in configuration["final"]
    ]

    validate_experiments(baseline + final)

    if baseline[0]["split"] != split:
        raise ValueError("Unexpected dataset split")

    comparison = {}

    for metric in METRICS:
        old = describe([
            r["summary"][metric] for r in baseline
        ])

        new = describe([
            r["summary"][metric] for r in final
        ])

        comparison[metric] = {
            "baseline": old,
            "final": new,
            "absolute_change": (
                new["mean"] - old["mean"]
            ),
            "relative_improvement_percent":
                relative_improvement(
                    old["mean"],
                    new["mean"],
                ),
        }

    return comparison


def main():
    summary = {}

    for split, configuration in EXPERIMENTS.items():
        comparison = compare_split(
            split, configuration
        )

        summary[split] = comparison

        print("\n" + "=" * 90)
        print(split.upper())
        print("=" * 90)

        print(
            f"{'Metric':25} "
            f"{'Baseline':>10} "
            f"{'Final':>10} "
            f"{'Change':>10} "
            f"{'Base SD':>10} "
            f"{'Final SD':>10}"
        )

        for metric, data in comparison.items():
            old = data["baseline"]
            new = data["final"]

            change = data[
                "relative_improvement_percent"
            ]

            change_text = (
                f"{change:+.2f}%"
                if change is not None
                else "N/A"
            )

            print(
                f"{metric:25} "
                f"{old['mean']:10.4f} "
                f"{new['mean']:10.4f} "
                f"{change_text:>10} "
                f"{old['std']:10.6f} "
                f"{new['std']:10.6f}"
            )

    output = RESULTS / "final_comparison.json"

    output.write_text(
        json.dumps(
            summary,
            indent=2,
            ensure_ascii=False,
        ) + "\n",
        encoding="utf-8",
    )

    print("\nComparison saved to:", output)


if __name__ == "__main__":
    main()
