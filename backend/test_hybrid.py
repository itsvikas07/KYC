from hybrid_service import hybrid_search


question = input("Enter your question: ")

results = hybrid_search(question, top_k=5)

for result in results:

    print("\nDocument:", result["document_name"])

    print("Page:", result["page_number"])

    print("Chunk:", result["chunk_id"])

    print("Semantic score:", result.get("similarity"))

    print("BM25 score:", result.get("bm25_score"))

    print("Semantic rank:", result["semantic_rank"])

    print("Keyword rank:", result["keyword_rank"])

    print("RRF score:", result["rrf_score"])

    print("Text:", result["text"])

    print("-" * 50)