from pathlib import Path
from backend.ocr.pdf_ocr import extract_text_scanned


def main():
    pdf_path = Path("samples/scanned.pdf")
    text = extract_text_scanned(str(pdf_path))
    print(text[:1000])


if __name__ == "__main__":
    main()
