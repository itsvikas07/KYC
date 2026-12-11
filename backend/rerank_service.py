from sentence_transformers import CrossEncoder
from torch import nn
from hybrid_service import hybrid_search


rerank_model = CrossEncoder(
    "cross-encoder/ms-marco-MiniLM-L-6-v2",
    max_length=512,
    device="cpu"
)

MIN_RERANK_SCORE = 0.0

def rerank_results(question, results, top_k=5):

    if not results:
        return []

    pairs = []

    for result in results:

        pairs.append([
            question,
            result["text"]
        ])

    scores = rerank_model.predict(
        pairs,
        batch_size=8,
        activation_fn=nn.Identity(),
        show_progress_bar=False
    )

    reranked_results = []

    for i in range(len(results)):

        result = results[i].copy()

        result["rerank_score"] = float(scores[i])

        reranked_results.append(result)

    reranked_results.sort(
        key=lambda result: result["rerank_score"],
        reverse=True
    )

    return reranked_results[:top_k]

def filter_relevant_results(results):

    filtered_results = []

    for result in results:

        if result["rerank_score"] >= MIN_RERANK_SCORE:

            filtered_results.append(result)

    return filtered_results

def rerank_search(question, top_k=5):

    candidate_k = max(15, top_k * 3)

    results = hybrid_search(
        question,
        top_k=candidate_k
    )

    if not results:
        return []

    reranked_results = rerank_results(
        question,
        results,
        top_k=candidate_k
    )

    filtered_results = filter_relevant_results(
        reranked_results
    )

    return filtered_results[:top_k]