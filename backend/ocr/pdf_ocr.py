from pdf2image import convert_from_path
import pytesseract
from pathlib import Path


POPPLER_PATH = Path(r"C:\poppler\poppler-25.12.0\Library\bin")


def extract_text_scanned(pdf_path: str) -> str:
    """
    Extract text from a scanned (image-based) PDF using OCR.
    Slow path — used only when no selectable text exists.
    """

    pages = convert_from_path(
        pdf_path,
        dpi=300,
        poppler_path=str(POPPLER_PATH)
    )

    extracted_text = []

    for page_number, page in enumerate(pages, start=1):
        page_text = pytesseract.image_to_string(
            page,
            lang="eng",
            config="--psm 6"
        )

        extracted_text.append(
            f"\n--- Page {page_number} ---\n{page_text.strip()}"
        )

    return "\n".join(extracted_text)
