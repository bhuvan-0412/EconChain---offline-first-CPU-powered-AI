import pytesseract
from PIL import Image
import io

# Explicitly set the location path
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"


def extract_text_from_image(file_bytes) -> str:
    try:
        image = Image.open(io.BytesIO(file_bytes))
        text = pytesseract.image_to_string(image)
        return text
    except Exception as e:
        # This will print the real error to your web screen to help us fix it instantly
        return f"Error details: {str(e)}"
