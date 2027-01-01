
from advanced_service import advanced_search


questions = [
    "What is 23N504?",
    "Which textbooks should I refer for 23N604?",
    "What is the minimum attendance required?",
    "How many credits are required to complete the degree?",
    "Who is the owner of Jack?",
    "What is 99Z999?"
]


thresholds = [
    -10.0,
    -7.5,
    -5.0,
    -2.5,
    0.0,
    2.5
]


for question in questions:

    print("\n" + "=" * 60)

    print("Question:", question)

    results = advanced_search(
        question,
        top_k=15,
        apply_filter=False
    )

    print("\nRetrieved chunks:")

    for result in results:

        print(
            "Chunk:", result["chunk_id"],
            "Page:", result["page_number"],
            "Score:", round(result["rerank_score"], 4)
        )

    print("\nThreshold comparison:")

    for threshold in thresholds:

        count = 0

        for result in results:

            if result["rerank_score"] >= threshold:

                count += 1

        print(
            "Threshold:", threshold,
            "Accepted chunks:", count
        )
