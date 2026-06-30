def clean_extracted_text(text: str) -> str:
    """Normalizes whitespace and formats text for LLM consumption."""
    if not text:
        return ""
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    return "\n".join(lines)
