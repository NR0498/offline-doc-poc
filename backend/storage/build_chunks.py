from backend.ocr.extract_pages import extract_pages
from backend.utils.chunker import chunk_text


def build_chunks(pdf_path: str) -> list[dict]:
    pages = extract_pages(pdf_path)
    all_chunks = []

    for page in pages:
        chunks = chunk_text(page["text"])
        for idx, chunk in enumerate(chunks):
            all_chunks.append({
                "page": page["page"],
                "chunk_id": idx,
                "text": chunk
            })

    return all_chunks
