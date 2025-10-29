import pytesseract
from PIL import Image

def extract_text(image_path: str) -> str:
    """Extract text from invoice image using Tesseract OCR"""
    try:
        img = Image.open(image_path)
        text = pytesseract.image_to_string(img)
        return text
    except Exception as e:
        return f"Error: {str(e)}"
