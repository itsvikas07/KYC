from keyword_service import keyword_search


question = input("Enter your question: ")

results = keyword_search(question, top_k=3)

for result in results:

    print("\nDocument:", result["document_name"])

    print("Page:", result["page_number"])

    print("Chunk:", result["chunk_id"])

    print("BM25 Score:", result["bm25_score"])

    print("Text:", result["text"])

    print("-" * 50)