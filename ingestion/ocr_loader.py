import pytesseract
from PIL import Image

# 👇 THIS LINE GOES HERE (very important)
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

def extract_text_from_image(image_path):
    text = pytesseract.image_to_string(Image.open(image_path))
    return text


if __name__ == "__main__":
    image_path = "data/sample_scan.png"
    text = extract_text_from_image(image_path)
    print(text)
