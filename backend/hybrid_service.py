from vector_service import semantic_search
from keyword_service import keyword_search




RRF_K = 60

MIN_SEMANTIC_SIMILARITY = 0.30


def reciprocal_rank_fusion(
    semantic_results,
    keyword_results,
    top_k=5
):

    merged_results = {}

    for rank, result in enumerate(
        semantic_results,
        start=1
    ):

        key = (
            result["document_id"],
            result["chunk_id"]
        )

        merged_results[key] = result.copy()

        merged_results[key]["rrf_score"] = (
            1 / (RRF_K + rank)
        )

        merged_results[key]["semantic_rank"] = rank

        merged_results[key]["keyword_rank"] = None

        merged_results[key]["bm25_score"] = None

    for rank, result in enumerate(
        keyword_results,
        start=1
    ):

        key = (
            result["document_id"],
            result["chunk_id"]
        )

        if key not in merged_results:

            merged_results[key] = result.copy()

            merged_results[key]["rrf_score"] = 0.0

            merged_results[key]["similarity"] = None

            merged_results[key]["semantic_rank"] = None

        merged_results[key]["rrf_score"] += (
            1 / (RRF_K + rank)
        )

        merged_results[key]["keyword_rank"] = rank

        merged_results[key]["bm25_score"] = (
            result["bm25_score"]
        )

    ranked_results = sorted(
        merged_results.values(),
        key=lambda result: result["rrf_score"],
        reverse=True
    )

    return ranked_results[:top_k]

def hybrid_search(question, top_k=5):

    candidate_k = max(10, top_k * 2)

    semantic_results = semantic_search(
        question,
        top_k=candidate_k
    )

    filtered_semantic_results = []

    for result in semantic_results:

        if result["similarity"] >= MIN_SEMANTIC_SIMILARITY:

            filtered_semantic_results.append(result)

    keyword_results = keyword_search(
        question,
        top_k=candidate_k
    )

    results = reciprocal_rank_fusion(
        filtered_semantic_results,
        keyword_results,
        top_k=candidate_k * 2
    )
    return results[:top_k]
