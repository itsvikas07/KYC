from chunk_service import create_chunks

text = """
Students must maintain a minimum attendance
of 75 percent to appear for semester examinations.
"""

chunks = create_chunks(text, 5, 2)

for i in range(len(chunks)):
    print("Chunk", i + 1)
    print(chunks[i])
    print()