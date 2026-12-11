import numpy as np

from db import get_connection

from embedding_service import (
    generate_embeddingss
)


def store_chunks(chunks):

    if not chunks:
        return 0

    texts = []

    for chunk in chunks:

        texts.append(chunk["text"])

    embeddings = generate_embeddingss(texts)

    records = []

    for i in range(len(chunks)):

        chunk = chunks[i]

        records.append((

            chunk["document_id"],

            chunk["document_name"],

            chunk["page_number"],

            chunk["chunk_id"],

            chunk["text"],

            np.array(
                embeddings[i],
                dtype=np.float32
            )

        ))

    query = """
        INSERT INTO document_chunks (
            document_id,
            document_name,
            page_number,
            chunk_id,
            text,
            embedding
        )
        VALUES (%s, %s, %s, %s, %s, %s)

        ON CONFLICT (document_id, chunk_id)

        DO UPDATE SET
            document_name = EXCLUDED.document_name,
            page_number = EXCLUDED.page_number,
            text = EXCLUDED.text,
            embedding = EXCLUDED.embedding
    """

    with get_connection() as connection:

        with connection.cursor() as cursor:

            cursor.executemany(query, records)

    return len(records)
def semantic_search(question, top_k=5):

    query_embedding = generate_embeddingss(question)

    query_vector = np.array(
        query_embedding,
        dtype=np.float32
    )

    query = """
        SELECT
            document_id,
            document_name,
            page_number,
            chunk_id,
            text,

            1 - (embedding <=> %s)
            AS similarity

        FROM document_chunks

        ORDER BY embedding <=> %s

        LIMIT %s
    """

    with get_connection() as connection:

        with connection.cursor() as cursor:

            cursor.execute(
                query,
                (
                    query_vector,
                    query_vector,
                    top_k
                )
            )

            rows = cursor.fetchall()

    results = []

    for row in rows:

        results.append({

            "document_id": str(row[0]),

            "document_name": row[1],

            "page_number": row[2],

            "chunk_id": row[3],

            "text": row[4],

            "similarity": float(row[5])

        })

    return results