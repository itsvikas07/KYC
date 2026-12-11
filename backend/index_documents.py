import json

from pathlib import Path

from vector_service import store_chunks


BASE_DIR = Path(__file__).resolve().parent

PROCESSED_DIR = BASE_DIR / "processed"

total_chunks = 0

for file_path in PROCESSED_DIR.glob("*.json"):

    print("Processing:", file_path.name)

    with open(
        file_path,
        "r",
        encoding="utf-8"
    ) as file:

        chunks = json.load(file)

    count = store_chunks(chunks)

    total_chunks += count

    print("Indexed chunks:", count)


print("Total indexed chunks:", total_chunks)