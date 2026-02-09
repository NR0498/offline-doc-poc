from pathlib import Path
from backend.ocr.pdf_detector import is_scanned_pdf


def main():
    digital_pdf = Path("samples/digital.pdf")
    scanned_pdf = Path("samples/scanned.pdf")

    print("Digital PDF detected as scanned?",
          is_scanned_pdf(str(digital_pdf)))

    print("Scanned PDF detected as scanned?",
          is_scanned_pdf(str(scanned_pdf)))


if __name__ == "__main__":
    main()
