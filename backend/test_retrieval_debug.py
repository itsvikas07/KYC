
from hybrid_service import hybrid_search
from rerank_service import rerank_results
from rerank_service import filter_relevant_results

question = "Which textbooks should I refer for 23N604?"

print("\n===== HYBRID SEARCH =====")

results = hybrid_search(question, top_k=15)

for result in results:

    print("\nChunk ID:", result["chunk_id"])
    print("Page:", result["page_number"])
    print("BM25:", result["bm25_score"])
    print("Similarity:", result["similarity"])
    print("RRF:", result["rrf_score"])
    print("Text:", result["text"])
    print("-" * 60)


print("\n===== AFTER RERANKING =====")

reranked = rerank_results(
    question,
    results,
    top_k=15
)

for result in reranked:

    print("\nChunk ID:", result["chunk_id"])
    print("Page:", result["page_number"])
    print("Rerank score:", result["rerank_score"])
    print("Text:", result["text"])
    print("-" * 60)


print("\n===== AFTER FILTERING =====")

filtered = filter_relevant_results(reranked)

for result in filtered:

    print("\nChunk ID:", result["chunk_id"])
    print("Page:", result["page_number"])
    print("Rerank score:", result["rerank_score"])
    print("Text:", result["text"])
    print("-" * 60)
