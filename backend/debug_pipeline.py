
import time

print("Importing semantic search...", flush=True)

start = time.perf_counter()

from vector_service import semantic_search

print("Import time:", time.perf_counter() - start)


print("\nImporting keyword search...", flush=True)

start = time.perf_counter()

from keyword_service import keyword_search

print("Import time:", time.perf_counter() - start)


print("\nImporting hybrid search...", flush=True)

from hybrid_service import hybrid_search


print("\nImporting reranker...", flush=True)

start = time.perf_counter()

from rerank_service import rerank_results

print("Import time:", time.perf_counter() - start)


question = input("\nEnter question: ")


# Step 1: Semantic search

print("\nSemantic search started...", flush=True)

start = time.perf_counter()

semantic_results = semantic_search(question, top_k=5)

print("Results:", len(semantic_results))

print("Time:", time.perf_counter() - start)


# Step 2: Keyword search

print("\nKeyword search started...", flush=True)

start = time.perf_counter()

keyword_results = keyword_search(question, top_k=5)

print("Results:", len(keyword_results))

print("Time:", time.perf_counter() - start)


# Step 3: Hybrid search

print("\nHybrid search started...", flush=True)

start = time.perf_counter()

hybrid_results = hybrid_search(question, top_k=5)

print("Results:", len(hybrid_results))

print("Time:", time.perf_counter() - start)


# Step 4: Reranking

print("\nReranking started...", flush=True)

start = time.perf_counter()

results = rerank_results(
    question,
    hybrid_results,
    top_k=5
)

print("Results:", len(results))

print("Time:", time.perf_counter() - start)


for result in results:

    print("\nChunk:", result["chunk_id"])

    print("Rerank score:", result["rerank_score"])


print("\nAll stages completed successfully!")
