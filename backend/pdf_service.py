import pymupdf


def clean_text(text):
    text = " ".join(text.split())
    return text


def extract_text(file_path):
    pages = []

    with pymupdf.open(file_path) as document:

        for i in range(len(document)):

            page = document[i]
            text = page.get_text()

            text = clean_text(text)

            pages.append({
                "page_number": i + 1,
                "text": text
            })

    return pages