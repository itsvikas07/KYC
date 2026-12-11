import time

print("Importing embedding model...", flush=True)

from embedding_service import generate_embeddingss

print("Model imported successfully!", flush=True)

question = "Who is the owner of Jack?"

print("Generating embedding...", flush=True)

start = time.perf_counter()

embedding = generate_embeddingss(question)

print("Embedding generated successfully!")
print("Dimensions:", len(embedding))
print("Time:", time.perf_counter() - start, "seconds")