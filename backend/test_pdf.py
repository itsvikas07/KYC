from pdf_service import extract_text

pages = extract_text("uploads/sample.pdf")

for page in pages:
    print("Page Number:", page["page_number"])
    print(page["text"])
    print("------------------------")