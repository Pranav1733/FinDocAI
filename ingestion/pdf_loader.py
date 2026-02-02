import pdfplumber

def extract_text_from_pdf(pdf_path):
    text = ""

    with pdfplumber.open(pdf_path) as pdf:
        for i, page in enumerate(pdf.pages):
            page_text = page.extract_text()
            if page_text:
                text += f"\n--- Page {i + 1} ---\n"
                text += page_text

    return text


if __name__ == "__main__":
    pdf_path = "data/sample_financial.pdf"
    text = extract_text_from_pdf(pdf_path)
    print(text[:1000])
