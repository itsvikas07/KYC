
import re

from functools import lru_cache
from rank_bm25 import BM25Okapi
from db import get_connection


STOP_WORDS = {
    "what", "who", "which", "when", "where",
    "how", "why", "is", "are", "was", "were",
    "the", "a", "an", "of", "to", "for",
    "and", "in", "on", "it", "i", "me",
    "my", "you", "please", "tell"
}


def tokenize(text):

    tokens = re.findall(
        r"[a-z0-9]+",
        text.lower()
    )

    return [
        token for token in tokens
        if token not in STOP_WORDS
    ]


def fetch_all_chunks():

    query = """
        SELECT
            document_id,
            document_name,
            page_number,
            chunk_id,
            text
        FROM document_chunks
        ORDER BY document_id, chunk_id
    """

    with get_connection() as connection:

        with connection.cursor() as cursor:

            cursor.execute(query)

            rows = cursor.fetchall()

    chunks = []

    for row in rows:

        chunks.append({
            "document_id": str(row[0]),
            "document_name": row[1],
            "page_number": row[2],
            "chunk_id": row[3],
            "text": row[4]
        })

    return chunks


@lru_cache(maxsize=1)
def get_bm25_index():

    print("Building BM25 index...")

    chunks = fetch_all_chunks()

    if not chunks:

        return None, []

    tokenized_corpus = []

    for chunk in chunks:

        tokenized_corpus.append(
            tokenize(chunk["text"])
        )

    if not any(tokenized_corpus):

        return None, []

    bm25 = BM25Okapi(
        tokenized_corpus,
        k1=1.5,
        b=0.75
    )

    return bm25, chunks


def invalidate_bm25_cache():

    get_bm25_index.cache_clear()

    print("BM25 cache cleared")


def keyword_search(question, top_k=10):

    bm25, chunks = get_bm25_index()

    if bm25 is None:

        return []

    query_tokens = tokenize(question)

    if not query_tokens:

        return []

    scores = bm25.get_scores(query_tokens)

    ranked_indices = sorted(
        range(len(scores)),
        key=lambda i: scores[i],
        reverse=True
    )

    results = []

    for index in ranked_indices:

        if scores[index] <= 0:

            continue

        result = chunks[index].copy()

        result["bm25_score"] = float(
            scores[index]
        )

        results.append(result)

        if len(results) >= top_k:

            break

    return results
