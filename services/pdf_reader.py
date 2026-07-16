import io
import logging

logger = logging.getLogger(__name__)

# Try importing fitz (PyMuPDF) for high quality digital layout extraction
try:
    import fitz
    _PYMUPDF_AVAILABLE = True
except ImportError:
    _PYMUPDF_AVAILABLE = False

from pypdf import PdfReader


def extract_text_from_pdf(file_bytes) -> str:
    """Extracts raw text content from uploaded PDF documents.

    Aligns with PyMuPDF as standard extraction engine, falling back to pypdf.
    """
    text = ""
    if _PYMUPDF_AVAILABLE:
        try:
            logger.info("Extracting text using PyMuPDF...")
            doc = fitz.open(stream=file_bytes, filetype="pdf")
            for page in doc:
                page_text = page.get_text()
                if page_text:
                    text += page_text
            doc.close()
            return text
        except Exception as e:
            logger.warning(f"PyMuPDF extraction failed, falling back to pypdf: {e}", exc_info=True)

    # Fallback to pypdf
    try:
        logger.info("Extracting text using pypdf fallback...")
        reader = PdfReader(io.BytesIO(file_bytes))
        for page in reader.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text
    except Exception as e:
        logger.error(f"pypdf extraction failed: {e}", exc_info=True)
        text = f"Error during PDF processing: {str(e)}"
    return text

