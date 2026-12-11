import math

from embedding_service import generate_embeddings


def cosine_similarity(a, b):

    dot_product = 0

    magnitude_a = 0

    magnitude_b = 0

    for i in range(len(a)):

        dot_product += a[i] * b[i]

        magnitude_a += a[i] ** 2

        magnitude_b += b[i] ** 2

    magnitude_a = math.sqrt(magnitude_a)

    magnitude_b = math.sqrt(magnitude_b)

    if magnitude_a == 0 or magnitude_b == 0:
        return 0

    return dot_product / (magnitude_a * magnitude_b)


sentence1 = "The library closes at 8 PM."

sentence2 = "What time does the library shut?"

sentence3 = "Hostel fees must be paid in June."

embedding1 = generate_embeddings(sentence1)

embedding2 = generate_embeddings(sentence2)

embedding3 = generate_embeddings(sentence3)

print(
    "Similarity between sentence 1 and 2:",
    cosine_similarity(embedding1, embedding2)
)

print(
    "Similarity between sentence 1 and 3:",
    cosine_similarity(embedding1, embedding3)
)
documents = [
    "Students must maintain 75 percent attendance.",
    "The library closes at 8 PM.",
    "Hostel fees must be paid before June 15.",
    "Students can borrow books for 14 days."
]

question = "When does the library shut?"

query_embedding = generate_embeddingss(question)

results = []

for document in documents:

    document_embedding = generate_embeddingss(document)

    score = cosine_similarity(
        query_embedding,
        document_embedding
    )

    results.append((document, score))

results.sort(
    key=lambda x: x[1],
    reverse=True
)

for document, score in results:

    print("Document:", document)

    print("Similarity:", score)

    print()