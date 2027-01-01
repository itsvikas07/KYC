
from multi_query_service import multi_query_search
from contextual_service import enrich_results
from rerank_service import rerank_results
from rerank_service import filter_relevant_results
from neighbor_service import expand_neighbors

import time


def advanced_search(question, top_k=5, apply_filter=True):

    total_start = time.perf_counter()

    candidate_k = max(15, top_k * 3)

    print("\n========== ADVANCED SEARCH ==========")
    print("Question:", question)
    print("Candidate K:", candidate_k)
    print("Final Top K:", top_k)

    # Stage 1: Multi-query retrieval

    start = time.perf_counter()

    results = multi_query_search(
        question,
        top_k=candidate_k
    )

    print(
        "\nMulti-query retrieval:",
        round(time.perf_counter() - start, 3),
        "seconds"
    )

    print("Retrieved candidates:", len(results))

    if not results:

        print("ERROR: Multi-query retrieval returned no results")

        return []

    for result in results:

        print(
            "Retrieved chunk:",
            result["chunk_id"],
            "| Page:",
            result["page_number"]
        )

    # Stage 2: Context enrichment

    start = time.perf_counter()

    enriched_results = enrich_results(
        results,
        window=2
    )

    print(
        "\nContext enrichment:",
        round(time.perf_counter() - start, 3),
        "seconds"
    )

    print("Enriched candidates:", len(enriched_results))

    if not enriched_results:

        print("ERROR: Context enrichment returned no results")

        return []

    for result in enriched_results:

        print(
            "Chunk:",
            result["chunk_id"],
            "| Original length:",
            len(result["text"]),
            "| Enriched length:",
            len(result.get("rerank_text", result["text"]))
        )

    # Stage 3: Cross-encoder reranking

    start = time.perf_counter()

    reranked_results = rerank_results(
        question,
        enriched_results,
        top_k=len(enriched_results)
    )

    print(
        "\nReranking:",
        round(time.perf_counter() - start, 3),
        "seconds"
    )

    print("Reranked candidates:", len(reranked_results))

    if not reranked_results:

        print("ERROR: Reranking returned no results")

        return []

    # Stage 4: Relevance filtering

    if apply_filter:

        reranked_results = filter_relevant_results(
            reranked_results
        )

    else:

        print("\nRelevance filtering disabled")

    # Stage 5: Final results

    final_results = reranked_results[:top_k]

    print("\n========== FINAL RESULTS ==========")

    print("Final result count:", len(final_results))

    print(
        "Total advanced search time:",
        round(time.perf_counter() - total_start, 3),
        "seconds"
    )

    return final_results


def advanced_context_search(question, top_k=5):

    results = advanced_search(
        question,
        top_k
    )

    print("\n========== BEFORE NEIGHBOR EXPANSION ==========")

    print("Total results:", len(results))

    for result in results:

        print(
            "Chunk:", result["chunk_id"],
            "| Page:", result["page_number"]
        )

    if not results:

        print("Advanced search returned no results")

        return []

    expanded_results = expand_neighbors(
        results,
        window=2
    )

    print("\n========== AFTER NEIGHBOR EXPANSION ==========")

    print("Total expanded results:", len(expanded_results))

    for result in expanded_results:

        print(
            "Chunk:", result["chunk_id"],
            "| Page:", result["page_number"],
            "| Text length:", len(result["text"])
        )

    return expanded_results
