
from db import get_connection
from llm_service import generate_answer
from rag_service import SYSTEM_PROMPT

question = "Which textbooks should I refer for 23N604?"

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

context = ""

for i in range(len(rows)):

    context += f"""
[Source {i + 1}]
Document: reg_book.pdf
Page: {rows[i][1]}
Content: {rows[i][2]}
"""

prompt = f"""
College document context:

--- BEGIN CONTEXT ---

{context}

--- END CONTEXT ---

Student question:

{question}
"""

print("Generating answer...", flush=True)

answer = generate_answer(prompt, SYSTEM_PROMPT)

print("\n===== GENERATED ANSWER =====\n")

print(answer)
