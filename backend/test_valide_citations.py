from citation_service import validate_citations

sources = [
    {"document_name": "reg_book.pdf", "page_number": 23},
    {"document_name": "reg_book.pdf", "page_number": 24}
]

print(
    validate_citations(
        "Computer Networks. [Source 1]",
        sources
    )
)

print(
    validate_citations(
        "Computer Networks. [Source 99]",
        sources
    )
)

print(
    validate_citations(
        "Computer Networks.",
        sources
    )
)