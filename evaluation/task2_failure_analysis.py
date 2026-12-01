
import csv
import json
import re
from pathlib import Path

from config.variants import VARIANTS
from pipeline.retriever import retrieve
from evaluation.metrics import calculate_metrics, extractive_answer

ROOT = Path(__file__).resolve().parent.parent
DATASET = ROOT / "data" / "golden_30.jsonl"
DETAILS = ROOT / "reports" / "task1_detailed_results.csv"
REPORTS = ROOT / "reports"

METRICS = [
    "faithfulness",
    "answer_relevancy",
    "context_precision",
    "context_recall"
]


def load_questions():
    with open(DATASET, encoding="utf-8") as file:
        return {
            item["question_id"]: item
            for item in (json.loads(line) for line in file if line.strip())
        }


def load_variant_a_results():
    with open(DETAILS, newline="", encoding="utf-8") as file:
        return [
            row for row in csv.DictReader(file)
            if row["variant"] == "A"
        ]


def average_score(scores):
    return sum(scores[m] for m in METRICS) / len(METRICS)


def evaluate(question, chunks, answer):
    return calculate_metrics(
        question["question"],
        question["ground_truth"],
        question["expected_source"],
        chunks,
        answer
    )



def improved_answer(question, chunks):
    import re

    stop_words = {
        "where", "when", "what", "why", "who", "how",
        "can", "could", "should", "would", "the", "a",
        "an", "is", "are", "was", "were", "do", "does",
        "did", "their", "they", "to", "of", "in", "on",
        "for", "and", "or", "through", "employees",
        "employee"
    }

    question_words = set(
        re.findall(r"\b[a-zA-Z]+\b", question.lower())
    )

    keywords = question_words - stop_words

    best_sentence = ""
    best_score = 0

    for chunk in chunks:
        sentences = re.split(r"(?<=[.!?])\s+", chunk["text"])

        for sentence in sentences:
            sentence_words = set(
                re.findall(r"\b[a-zA-Z]+\b", sentence.lower())
            )

            overlap = keywords.intersection(sentence_words)

            if not overlap:
                continue

            score = len(overlap) / max(len(keywords), 1)

            if score > best_score:
                best_score = score
                best_sentence = sentence.strip()

    if best_sentence:
        return best_sentence

    return ""

    candidates.sort(key=lambda item: item[0], reverse=True)
    return candidates[0][1]


def main():
    questions = load_questions()
    variant_a = VARIANTS["A"]

    original_results = load_variant_a_results()

    # Select eight lowest-scoring questions.
    worst_eight = sorted(
        original_results,
        key=lambda row: sum(
            float(row[m]) for m in METRICS
        ) / len(METRICS)
    )[:8]

    failure_rows = []

    print("=" * 65)
    print("TASK 2: CORRECTED FAILURE ANALYSIS")
    print("=" * 65)

    for old_result in worst_eight:
        question = questions[old_result["question_id"]]

        original_chunks = retrieve(
            question["question"],
            variant_a
        )

        expected_source = question["expected_source"]

        source_found = any(
            chunk["source"] == expected_source
            for chunk in original_chunks
        )

        before_answer = extractive_answer(
            question["question"],
            original_chunks
        )

        before_scores = evaluate(
            question,
            original_chunks,
            before_answer
        )

        if source_found:
            failure_type = "Generation Failure"

            # Fix: improved sentence-selection prompt logic.
            fixed_chunks = original_chunks
            after_answer = improved_answer(
                question["question"],
                fixed_chunks
            )

            fix_applied = "Improved answer selection logic"

        else:
            failure_type = "Retrieval Failure"

            # Fix: increase chunk size and use hybrid retrieval.
            fixed_config = {
                "chunk_size": 512,
                "chunk_overlap": 80,
                "retrieval_type": "hybrid",
                "top_k": 8,
                "reranker": False
            }

            fixed_chunks = retrieve(
                question["question"],
                fixed_config
            )

            after_answer = improved_answer(
                question["question"],
                fixed_chunks
            )

            fix_applied = "Larger chunks + hybrid retrieval + top_k 8"

        after_scores = evaluate(
            question,
            fixed_chunks,
            after_answer
        )

        before_avg = average_score(before_scores)
        after_avg = average_score(after_scores)

        row = {
            "question_id": question["question_id"],
            "question": question["question"],
            "failure_type": failure_type,
            "fix_applied": fix_applied,
            "before_average": round(before_avg, 4),
            "after_average": round(after_avg, 4),
            "improvement": round(after_avg - before_avg, 4),
            "before_source_found": source_found,
            "after_source_found": any(
                chunk["source"] == expected_source
                for chunk in fixed_chunks
            )
        }

        for metric in METRICS:
            row["before_" + metric] = before_scores[metric]
            row["after_" + metric] = after_scores[metric]

        failure_rows.append(row)

    output = REPORTS / "task2_failure_analysis.csv"

    with open(output, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=failure_rows[0].keys()
        )
        writer.writeheader()
        writer.writerows(failure_rows)

    print("\nBEFORE / AFTER RESULTS")
    print("-" * 65)

    for row in failure_rows:
        print(
            row["question_id"],
            "|", row["failure_type"],
            "| Before:", row["before_average"],
            "| After:", row["after_average"],
            "| Improvement:", row["improvement"]
        )

    retrieval_count = sum(
        row["failure_type"] == "Retrieval Failure"
        for row in failure_rows
    )

    generation_count = len(failure_rows) - retrieval_count

    print("\nTOTAL QUESTIONS:", len(failure_rows))
    print("Retrieval failures:", retrieval_count)
    print("Generation failures:", generation_count)

    overall_before = sum(
        row["before_average"] for row in failure_rows
    ) / len(failure_rows)

    overall_after = sum(
        row["after_average"] for row in failure_rows
    ) / len(failure_rows)

    print("\nOVERALL BEFORE:", round(overall_before, 4))
    print("OVERALL AFTER:", round(overall_after, 4))
    print("OVERALL IMPROVEMENT:", round(overall_after - overall_before, 4))

    print("\nReport saved:", output)

    print("\nFUTURE IMPROVEMENTS")
    print("1. Use genuine semantic embeddings.")
    print("2. Add a trained cross-encoder reranker.")
    print("3. Use an LLM for answer generation and prompt optimization.")
    print("4. Use genuine RAGAS evaluation.")
    print("5. Expand the golden dataset and manually validate ground truth.")


if __name__ == "__main__":
    main()