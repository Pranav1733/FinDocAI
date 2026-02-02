from ingestion.pdf_loader import extract_text_from_pdf
from ingestion.word_loader import extract_text_from_word
from ingestion.ocr_loader import extract_text_from_image
from rag.chunking import chunk_text


def get_all_chunks():
    pdf_text = extract_text_from_pdf("data/sample_financial.pdf")
    word_text = extract_text_from_word("data/sample_financial.docx")
    ocr_text = extract_text_from_image("data/sample_scan.png")

    full_text = pdf_text + "\n" + word_text + "\n" + ocr_text

    chunks = chunk_text(full_text)
    return chunks


if __name__ == "__main__":
    chunks = get_all_chunks()
    print(f"Total chunks created: {len(chunks)}")
    print("\nSample chunk:\n")
    print(chunks[0])
