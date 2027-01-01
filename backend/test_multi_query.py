import time

from multi_query_service import multi_query_search

question = input("Enter question: ")

start = time.perf_counter()

results = multi_query_search(
    question,
    top_k=15
)

for result in results:

    print("\nChunk ID:", result["chunk_id"])

    print("Page:", result["page_number"])

    print("Score:", result["multi_query_score"])

    print("Matched queries:", result["matched_queries"])

    print("Text:", result["text"])

    print("-" * 60)

print("\nTotal time:", time.perf_counter() - start)