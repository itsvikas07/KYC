from hybrid_service import hybrid_search
from rerank_service import rerank_results
from rerank_service import filter_relevant_results
import time

question = input("Enter your question: ")

start_time = time.perf_counter()

results = hybrid_search(question, top_k=15)

print("\nBEFORE RERANKING")

for result in results:

    print(
        result["chunk_id"],
        result["document_name"],
        result["rrf_score"]
    )

reranked_results = rerank_results(
    question,
    results,
    top_k=15
)

print("\nAFTER RERANKING")

for result in reranked_results:

    print("\nDocument:", result["document_name"])

    print("Page:", result["page_number"])

    print("Chunk:", result["chunk_id"])

    print("RRF score:", result["rrf_score"])

    print("Rerank score:", result["rerank_score"])

    print("Text:", result["text"])

    print("-" * 50)

filtered_results = filter_relevant_results(
    reranked_results
)

print("\nCandidates before filtering:", len(results))

print("Candidates after filtering:", len(filtered_results))

print(
    "Total time:",
    round(time.perf_counter() - start_time, 3),
    "seconds"
)