import pytesseract
from PIL import Image
import io
import shutil


def _get_tesseract_cmd() -> str:
    """Resolves the tesseract binary path: checks common Windows install location,
    then falls back to PATH. Returns the resolved path or 'tesseract' as default."""
    import os
    # Windows default installer path
    windows_default = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
    if os.path.isfile(windows_default):
        return windows_default
    # Try PATH
    found = shutil.which("tesseract")
    if found:
        return found
    # Return default and let pytesseract surface the error gracefully
    return "tesseract"


# Set at module load — works on Windows and Linux
pytesseract.pytesseract.tesseract_cmd = _get_tesseract_cmd()

_TESSERACT_AVAILABLE: bool = shutil.which(pytesseract.pytesseract.tesseract_cmd) is not None or (
    __import__("os").path.isfile(pytesseract.pytesseract.tesseract_cmd)
)


def extract_text_from_image(file_bytes: bytes) -> str:
    """Extracts text from an image using Tesseract OCR.

    Returns extracted text on success, or an error string prefixed with 'Error:'
    so callers can detect failure without raising exceptions.
    """
    if not _TESSERACT_AVAILABLE:
        return (
            "Error: Tesseract OCR is not installed on this system. "
            "To enable image analysis, install Tesseract from "
            "https://github.com/UB-Mannheim/tesseract/wiki and restart the app."
        )
    try:
        image = Image.open(io.BytesIO(file_bytes))
        text = pytesseract.image_to_string(image)
        return text
    except Exception as e:
        return f"Error: OCR processing failed — {str(e)}"
