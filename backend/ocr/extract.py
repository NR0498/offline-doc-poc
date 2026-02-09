from backend.ocr.pdf_detector import is_scanned_pdf
from backend.ocr.pdf_test import extract_text_digital
from backend.ocr.pdf_ocr import extract_text_scanned


def extract_text_from_pdf(pdf_path: str) -> str:
    """
    Unified PDF text extraction.
    Automatically chooses fast or slow path.
    """

    if is_scanned_pdf(pdf_path):
        print("[INFO] Scanned PDF detected → using OCR")
        return extract_text_scanned(pdf_path)
    else:
        print("[INFO] Digital PDF detected → direct extraction")
        return extract_text_digital(pdf_path)
