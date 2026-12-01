
import re


def tokenize(text):
    return set(re.findall(r"\b[a-z0-9]+\b", text.lower()))


def extractive_answer(question, retrieved_chunks):
    """Select the sentence most relevant to the question."""
    if not retrieved_chunks:
        return ""

    query_words = tokenize(question)
    best_sentence = ""
    best_score = -1

    for chunk in retrieved_chunks:
        sentences = re.split(r"(?<=[.!?])\s+", chunk["text"])

        for sentence in sentences:
            sentence_words = tokenize(sentence)

            if not sentence_words:
                continue

            score = len(query_words & sentence_words) / max(
                len(query_words), 1
            )

            if score > best_score:
                best_score = score
                best_sentence = sentence

    return best_sentence


def calculate_metrics(question, ground_truth, expected_source,
                      retrieved_chunks, answer):
    context = " ".join(
        chunk["text"] for chunk in retrieved_chunks
    )

    relevant_chunks = [
        chunk for chunk in retrieved_chunks
        if chunk["source"] == expected_source
    ]

    # Custom context precision proxy
    context_precision = (
        len(relevant_chunks) / len(retrieved_chunks)
        if retrieved_chunks else 0.0
    )

    # Custom context recall proxy
    truth_words = tokenize(ground_truth)
    context_words = tokenize(context)

    context_recall = (
        len(truth_words & context_words) / len(truth_words)
        if truth_words else 0.0
    )

    # Custom faithfulness proxy
    answer_words = tokenize(answer)
    faithfulness = (
        len(answer_words & context_words) / len(answer_words)
        if answer_words else 0.0
    )

    # Custom answer relevance proxy
    relevancy = (
        len(answer_words & truth_words) / len(truth_words)
        if truth_words else 0.0
    )

    return {
        "faithfulness": round(faithfulness, 4),
        "answer_relevancy": round(relevancy, 4),
        "context_precision": round(context_precision, 4),
        "context_recall": round(context_recall, 4)
    }