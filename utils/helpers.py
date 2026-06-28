def clean_extracted_text(text: str) -> str:
    """Normalizes whitespace and prepares columned newspaper layouts for the LLM."""
    if not text:
        return ""
    # Remove weird characters and fix line endings
    lines = [line.strip() for line in text.split("\n") if line.strip()]
    return " ".join(lines)