
from multi_query_service import multi_query_search
from contextual_service import enrich_results
from rerank_service import rerank_results
from rerank_service import filter_relevant_results
from rerank_service import MIN_RERANK_SCORE
from neighbor_service import expand_neighbors


question = input("Enter your question: ")

# Stage 1: Multi-query retrieval

results = multi_query_search(
    question,
    top_k=15
)

print("\n===== STAGE 1: MULTI-QUERY RETRIEVAL =====")

print("Total results:", len(results))

for result in results:

    print(
        "Document:", result["document_name"],
        "Chunk:", result["chunk_id"],
        "Page:", result["page_number"]
    )


# Stage 2: Contextual enrichment

enriched_results = enrich_results(
    results,
    window=2
)

print("\n===== STAGE 2: CONTEXTUAL ENRICHMENT =====")

print("Total enriched results:", len(enriched_results))


# Stage 3: Reranking

reranked_results = rerank_results(
    question,
    enriched_results,
    top_k=len(enriched_results)
)

print("\n===== STAGE 3: RERANKING =====")

for rank, result in enumerate(
    reranked_results,
    start=1
):

    print("\nRank:", rank)

    print("Document:", result["document_name"])

    print("Chunk:", result["chunk_id"])

    print("Page:", result["page_number"])

    print("Score:", result["rerank_score"])

    print("Original text:", result["text"])

    print("-" * 60)


# Stage 4: Relevance filtering

filtered_results = filter_relevant_results(
    reranked_results
)

print("\n===== STAGE 4: FILTERING =====")

print("Minimum threshold:", MIN_RERANK_SCORE)

print("Before filtering:", len(reranked_results))

print("After filtering:", len(filtered_results))


# Stage 5: Neighbour expansion without filtering

expanded_results = expand_neighbors(
    reranked_results[:5],
    window=2
)

print("\n===== STAGE 5: EXPANDED CONTEXT =====")

for result in expanded_results:

    print(
        "Document:", result["document_name"],
        "Chunk:", result["chunk_id"],
        "Page:", result["page_number"]
    )

print("Total expanded chunks:", len(expanded_results))
