from rag_service import build_context
from vector_service import semantic_search


question = input("Enter your question: ")

results = semantic_search(question, top_k=3)

context, sources = build_context(results)

print("Constructed Context:")

print(context)

print("Context length:", len(context))

print("Number of sources:", len(sources))