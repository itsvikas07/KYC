from sentence_transformers import SentenceTransformer

model = SentenceTransformer(
    "sentence-transformers/all-MiniLM-L6-v2",
    local_files_only=True
)

def generate_embeddingss(data):
    embedding = model.encode(
        data,
        normalize_embeddings=True
    )

    return embedding.tolist()