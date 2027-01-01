
import time

from keyword_service import keyword_search
from keyword_service import invalidate_bm25_cache

from advanced_service import advanced_search
from rag_service import rag_answer


question = input("Enter question: ")


invalidate_bm25_cache()


print("\n===== BM25 COLD CACHE =====")

start = time.perf_counter()

keyword_search(question)

cold_time = time.perf_counter() - start

print("Time:", round(cold_time, 4))


print("\n===== BM25 WARM CACHE =====")

start = time.perf_counter()

keyword_search(question)

warm_time = time.perf_counter() - start

print("Time:", round(warm_time, 4))


if warm_time > 0:

    print(
        "BM25 speedup:",
        round(cold_time / warm_time, 2),
        "times"
    )


print("\n===== ADVANCED RETRIEVAL =====")

start = time.perf_counter()

results = advanced_search(question)

retrieval_time = time.perf_counter() - start

print("Retrieved chunks:", len(results))

print(
    "Retrieval time:",
    round(retrieval_time, 3)
)


print("\n===== COMPLETE RAG PIPELINE =====")

start = time.perf_counter()

result = rag_answer(question)

total_time = time.perf_counter() - start

print("\nAnswer:", result["answer"])

print(
    "\nTotal response time:",
    round(total_time, 3)
)
