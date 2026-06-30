import io
from pypdf import PdfReader


def extract_text_from_pdf(file_bytes) -> str:
    """Extracts raw text content from uploaded PDF documents."""
    text = ""
    try:
        reader = PdfReader(io.BytesIO(file_bytes))
        for page in reader.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text
    except Exception as e:
        text = f"Error during PDF processing: {str(e)}"
    return text
