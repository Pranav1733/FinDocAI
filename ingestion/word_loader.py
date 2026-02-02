from docx import Document

def extract_text_from_word(doc_path):
    doc = Document(doc_path)
    text = ""

    for para in doc.paragraphs:
        text += para.text + "\n"

    return text


if __name__ == "__main__":
    doc_path = "data/sample_financial.docx"
    text = extract_text_from_word(doc_path)
    print(text[:1000])
