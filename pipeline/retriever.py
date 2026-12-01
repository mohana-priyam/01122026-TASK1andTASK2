
import json
import re
from pathlib import Path
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


ROOT_DIR = Path(__file__).resolve().parent.parent
DOCUMENT_PATH = ROOT_DIR / "data" / "documents.json"


def load_documents():
    with open(DOCUMENT_PATH, "r", encoding="utf-8") as file:
        return json.load(file)


def split_documents(documents, chunk_size, chunk_overlap):
    chunks = []

    for document in documents:
        words = document["text"].split()
        start = 0

        while start < len(words):
            end = start + chunk_size
            text = " ".join(words[start:end])

            chunks.append({
                "text": text,
                "source": document["source"],
                "chunk_id": f"{document['id']}_{start}"
            })

            if end >= len(words):
                break

            start = end - chunk_overlap

    return chunks


def keyword_score(query, text):
    query_words = set(re.findall(r"\w+", query.lower()))
    text_words = set(re.findall(r"\w+", text.lower()))

    if not query_words:
        return 0.0

    return len(query_words.intersection(text_words)) / len(query_words)


def retrieve(query, variant):
    documents = load_documents()

    chunks = split_documents(
        documents,
        variant["chunk_size"],
        variant["chunk_overlap"]
    )

    corpus = [chunk["text"] for chunk in chunks]

    vectorizer = TfidfVectorizer(
        stop_words="english",
        ngram_range=(1, 2)
    )

    matrix = vectorizer.fit_transform(corpus + [query])
    query_vector = matrix[-1]
    document_vectors = matrix[:-1]

    scores = cosine_similarity(
        query_vector,
        document_vectors
    ).flatten()

    results = []

    for index, chunk in enumerate(chunks):
        vector_score = float(scores[index])
        keyword = keyword_score(query, chunk["text"])

        if variant["retrieval_type"] == "hybrid":
            final_score = (0.6 * vector_score) + (0.4 * keyword)
        else:
            final_score = vector_score

        if variant["reranker"]:
            rerank_score = keyword_score(query, chunk["text"])
            final_score = (0.7 * final_score) + (0.3 * rerank_score)

        results.append({
            "source": chunk["source"],
            "text": chunk["text"],
            "vector_score": vector_score,
            "keyword_score": keyword,
            "score": final_score
        })

    results.sort(
        key=lambda item: item["score"],
        reverse=True
    )

    return results[:variant["top_k"]]