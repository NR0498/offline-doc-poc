import re


def clean_text(text: str) -> str:
    """
    Light text normalization.
    Do NOT aggressively modify OCR output.
    """

    # Normalize whitespace
    text = re.sub(r"\s+", " ", text)

    # Remove non-printable characters
    text = re.sub(r"[^\x09\x0A\x0D\x20-\x7E]", " ", text)

    return text.strip()
