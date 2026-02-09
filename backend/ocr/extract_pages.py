import fitz  # PyMuPDF
from backend.ocr.pdf_detector import is_scanned_pdf
from backend.ocr.pdf_test import extract_text_digital
from backend.ocr.pdf_ocr import extract_text_scanned


def extract_pages(pdf_path: str) -> list[dict]:
    """
    Returns a list of {page_number, text}
    """

    pages = []

    if is_scanned_pdf(pdf_path):
        # OCR path (already page-aware)
        text = extract_text_scanned(pdf_path)
        raw_pages = text.split("--- Page ")

        for chunk in raw_pages:
            if not chunk.strip():
                continue
            page_no, page_text = chunk.split("---", 1)
            pages.append({
                "page": int(page_no.strip()),
                "text": page_text.strip()
            })
        return pages

    # Digital PDF path
    doc = fitz.open(pdf_path)
    for i, page in enumerate(doc, start=1):
        pages.append({
            "page": i,
            "text": page.get_text().strip()
        })

    return pages
