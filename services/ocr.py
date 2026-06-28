import pytesseract
from PIL import Image
import io

# If Tesseract is not added to your system PATH, uncomment and set the line below:
# pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

def extract_text_from_image(file_bytes) -> str:
    """Performs local optical character recognition on uploaded images."""
    try:
        image = Image.open(io.BytesIO(file_bytes))
        text = pytesseract.image_to_string(image)
        return text
    except Exception as e:
        return f"Error during OCR processing: {str(e)}"