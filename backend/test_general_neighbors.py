
from multi_query_service import multi_query_search
from neighbor_service import get_neighbor_chunks

question = input("Enter your question: ")

results = multi_query_search(
    question,
    top_k=5
)

if not results:

    print("No results found")

else:

    target = results[0]

    print("\n===== TARGET CHUNK =====")

    print("Document:", target["document_name"])
    print("Chunk ID:", target["chunk_id"])
    print("Page:", target["page_number"])
    print("Text:", target["text"])

    neighbors = get_neighbor_chunks(
        target["document_id"],
        target["chunk_id"],
        window=2
    )

    print("\n===== NEIGHBORING CHUNKS =====")

    for neighbor in neighbors:

        print("\nChunk ID:", neighbor["chunk_id"])
        print("Page:", neighbor["page_number"])
        print("Text:", neighbor["text"])
        print("-" * 60)

    print("\nTotal chunks:", len(neighbors))
