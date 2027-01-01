
import time

from advanced_service import advanced_search


question = input("Enter your question: ")

start = time.perf_counter()

results = advanced_search(
    question,
    top_k=10,
    apply_filter=False
)

for result in results:

    print("\nDocument:", result["document_name"])
    print("Chunk:", result["chunk_id"])
    print("Page:", result["page_number"])
    print("Rerank score:", result["rerank_score"])
    print("Text:", result["text"])

    print("-" * 60)

print("\nTotal results:", len(results))

print(
    "Total time:",
    round(time.perf_counter() - start, 3)
)
