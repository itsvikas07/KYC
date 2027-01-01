
from query_service import expand_query
from hybrid_service import hybrid_search


RRF_K = 60


def multi_query_search(question, top_k=15):

    queries = expand_query(question)

    merged_results = {}

    for query in queries:

        print("Searching:", query)

        results = hybrid_search(
            query,
            top_k=top_k
        )

        for rank, result in enumerate(
            results,
            start=1
        ):

            key = (
                result["document_id"],
                result["chunk_id"]
            )

            if key not in merged_results:

                merged_results[key] = result.copy()

                merged_results[key]["multi_query_score"] = 0.0

                merged_results[key]["matched_queries"] = []

            merged_results[key]["multi_query_score"] += (
                1 / (RRF_K + rank)
            )

            merged_results[key]["matched_queries"].append(
                query
            )

    ranked_results = sorted(
        merged_results.values(),
        key=lambda result: result["multi_query_score"],
        reverse=True
    )

    return ranked_results[:top_k]
