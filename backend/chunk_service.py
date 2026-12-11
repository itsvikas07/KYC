def create_chunks(text, chunk_size=150, overlap=30):

    if chunk_size <= 0 or overlap < 0 or overlap >= chunk_size:
        raise ValueError("Invalid chunk size or overlap")

    words = text.split()
    chunks = []

    start = 0

    while start < len(words):

        end = start + chunk_size

        chunk = " ".join(words[start:end])

        chunks.append(chunk)

        if end >= len(words):
            break

        start = end - overlap

    return chunks


def process_pages(pages, document_name):

    all_chunks = []
    chunk_id = 1

    for page in pages:

        chunks = create_chunks(page["text"])

        for chunk in chunks:

            all_chunks.append({
                "chunk_id": chunk_id,
                "document_name": document_name,
                "page_number": page["page_number"],
                "text": chunk
            })

            chunk_id += 1

    return all_chunks