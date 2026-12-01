import json
import csv
import time
from pathlib import Path
from collections import defaultdict

from config.variants import VARIANTS
from pipeline.retriever import retrieve
from evaluation.metrics import (
    calculate_metrics,
    extractive_answer
)

ROOT = Path(__file__).resolve().parent.parent
DATASET = ROOT / "data" / "golden_30.jsonl"
REPORTS = ROOT / "reports"

REPORTS.mkdir(exist_ok=True)

METRICS = [
    "faithfulness",
    "answer_relevancy",
    "context_precision",
    "context_recall"
]


def load_questions():
    with open(DATASET, "r", encoding="utf-8") as file:
        return [json.loads(line) for line in file if line.strip()]


def run_experiment():
    questions = load_questions()
    all_results = []
    summary = defaultdict(list)

    print("=" * 65)
    print("TASK 1: THREE CONFIGURATION VARIANT EVALUATION")
    print("=" * 65)
    print("Questions:", len(questions))
    print("Variants:", len(VARIANTS))

    for variant_id, variant in VARIANTS.items():
        print(f"\nRunning Variant {variant_id}: {variant['name']}")

        for question in questions:
            start_time = time.perf_counter()

            retrieved = retrieve(question["question"], variant)

            answer = extractive_answer(
                question["question"],
                retrieved
            )

            scores = calculate_metrics(
                question["question"],
                question["ground_truth"],
                question["expected_source"],
                retrieved,
                answer
            )

            elapsed = time.perf_counter() - start_time

            result = {
                "variant": variant_id,
                "question_id": question["question_id"],
                "question": question["question"],
                "expected_source": question["expected_source"],
                "retrieved_source": (
                    retrieved[0]["source"] if retrieved else ""
                ),
                "answer": answer,
                **scores,
                "time_seconds": round(elapsed, 6)
            }

            all_results.append(result)

            for metric in METRICS:
                summary[variant_id + "_" + metric].append(
                    scores[metric]
                )

            summary[variant_id + "_time"].append(elapsed)

        print("Completed:", len(questions), "questions")

    # Detailed per-question results
    detail_file = REPORTS / "task1_detailed_results.csv"

    with open(detail_file, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=all_results[0].keys()
        )
        writer.writeheader()
        writer.writerows(all_results)

    # Variant comparison
    comparison = []

    for variant_id in VARIANTS:
        row = {"variant": variant_id}

        for metric in METRICS:
            values = summary[variant_id + "_" + metric]
            row[metric] = round(sum(values) / len(values), 4)

        times = summary[variant_id + "_time"]

        row["average_time_seconds"] = round(
            sum(times) / len(times), 4
        )

        row["total_time_seconds"] = round(sum(times), 4)

        # Offline local evaluation makes no paid API calls.
        row["estimated_api_cost_inr"] = 0.0

        comparison.append(row)

    comparison_file = REPORTS / "task1_comparison.csv"

    with open(comparison_file, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=comparison[0].keys()
        )
        writer.writeheader()
        writer.writerows(comparison)

    print("\nTASK 1 COMPARISON")
    print("-" * 65)

    for row in comparison:
        print(
            f"Variant {row['variant']} | "
            f"Faith: {row['faithfulness']:.4f} | "
            f"Relevancy: {row['answer_relevancy']:.4f} | "
            f"Ctx-Prec: {row['context_precision']:.4f} | "
            f"Ctx-Recall: {row['context_recall']:.4f} | "
            f"Avg Time: {row['average_time_seconds']:.4f}s"
        )

    best = max(
        comparison,
        key=lambda row: (
            row["faithfulness"]
            + row["answer_relevancy"]
            + row["context_precision"]
            + row["context_recall"]
        ) / 4
    )

    print("\nBest variant by average custom metric score:", best["variant"])
    print("Estimated paid API cost: Rs. 0.00")
    print("\nDetailed results:", detail_file)
    print("Comparison report:", comparison_file)


if __name__ == "__main__":
    run_experiment()

