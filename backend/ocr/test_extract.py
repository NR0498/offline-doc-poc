from pathlib import Path
from backend.ocr.extract import extract_text_from_pdf


def main():
    digital_pdf = Path("samples/digital.pdf")
    scanned_pdf = Path("samples/scanned.pdf")

    print("\n=== DIGITAL PDF ===")
    digital_text = extract_text_from_pdf(str(digital_pdf))
    print(digital_text[:500])

    print("\n=== SCANNED PDF ===")
    scanned_text = extract_text_from_pdf(str(scanned_pdf))
    print(scanned_text[:500])


if __name__ == "__main__":
    main()
