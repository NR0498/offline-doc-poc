import fitz  # PyMuPDF


def is_scanned_pdf(pdf_path: str) -> bool:
    """
    Returns True if the PDF is scanned (image-only).
    Returns False if the PDF contains selectable text.
    """

    doc = fitz.open(pdf_path)

    for page in doc:
        text = page.get_text().strip()
        if text:
            # As soon as we find text, it's a digital PDF
            return False

    # No text found on any page → scanned PDF
    return True
