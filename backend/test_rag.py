from rag_service import rag_answer


question = input("Enter your question: ")

result = rag_answer(question)

print("\nQuestion:")

print(result["question"])

print("\nAnswer:")

print(result["answer"])

print("\nRetrieved Sources:")

for source in result["sources"]:

    print("Document:", source["document_name"])

    print("Page:", source["page_number"])

    print("Similarity:", source["similarity"])

    print("----------------------")