
from db import get_connection

document_id = "2f1e3fce-a7cb-475f-81c3-f8a354a2319f"

with get_connection() as connection:

    with connection.cursor() as cursor:

        cursor.execute("""
            SELECT
                chunk_id,
                page_number,
                text
            FROM document_chunks
            WHERE document_id = %s
            AND chunk_id BETWEEN %s AND %s
            ORDER BY chunk_id
        """, (document_id, 120, 122))

        rows = cursor.fetchall()

combined_text = ""

for row in rows:

    print("\nChunk ID:", row[0])
    print("Page:", row[1])
    print("Text:", row[2])
    print("-" * 60)

    combined_text += row[2] + "\n"

print("\n===== COMBINED CONTEXT =====")

print(combined_text)
