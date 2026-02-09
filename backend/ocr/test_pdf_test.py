from pathlib import Path
from backend.ocr.pdf_test import extract_text_digital

pdf_path = Path("samples/digital.pdf")
text = extract_text_digital(str(pdf_path))

print(text[:500])
