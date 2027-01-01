
import time

from multi_query_service import multi_query_search
from contextual_service import enrich_results
from rerank_service import rerank_results


question = input("Enter your question: ")

results = multi_query_search(
    question,
    top_k=15
)

print("\n===== ORIGINAL RERANKING =====")

start = time.perf_counter()

original_results = rerank_results(
    question,
    results,
    top_k=len(results)
)

original_time = time.perf_counter() - start

original_scores = {}

for result in original_results:

    key = (
        result["document_id"],
        result["chunk_id"]
    )

    original_scores[key] = result["rerank_score"]

    print(
        "Chunk:", result["chunk_id"],
        "Score:", result["rerank_score"]
    )


print("\n===== CONTEXTUAL ENRICHMENT =====")

start = time.perf_counter()

enriched_results = enrich_results(
    results,
    window=2
)

enrichment_time = time.perf_counter() - start


print("\n===== CONTEXTUAL RERANKING =====")

start = time.perf_counter()

contextual_results = rerank_results(
    question,
    enriched_results,
    top_k=len(enriched_results)
)

contextual_time = time.perf_counter() - start


for result in contextual_results:

    key = (
        result["document_id"],
        result["chunk_id"]
    )

    old_score = original_scores[key]

    new_score = result["rerank_score"]

    print("\nDocument:", result["document_name"])
    print("Chunk:", result["chunk_id"])
    print("Page:", result["page_number"])

    print("Original score:", round(old_score, 4))
    print("Contextual score:", round(new_score, 4))

    print(
        "Score difference:",
        round(new_score - old_score, 4)
    )

    print("Text:", result["text"])

    print("-" * 60)


print("\n===== PERFORMANCE =====")

print(
    "Original reranking:",
    round(original_time, 3),
    "seconds"
)

print(
    "Context enrichment:",
    round(enrichment_time, 3),
    "seconds"
)

print(
    "Contextual reranking:",
    round(contextual_time, 3),
    "seconds"
)
