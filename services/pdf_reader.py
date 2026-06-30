import fitz  # PyMuPDF


def extract_text_from_pdf(file_bytes) -> str:
    """Extracts raw text content from uploaded PDF documents."""
    text = ""
    try:
        doc = fitz.open(stream=file_bytes, filetype="pdf")
        for page in doc:
            text += page.get_text()
        doc.close()
    except Exception as e:
        text = f"Error during PDF processing: {str(e)}"
    return text
