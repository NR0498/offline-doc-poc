from fastapi import FastAPI, UploadFile, File
from pathlib import Path
import uuid

from backend.storage.build_chunks import build_chunks
from backend.storage.store import save_chunks, load_chunks
from backend.utils.context_selector import select_context
from backend.llm.ollama_client import ask_llm

app = FastAPI()
DOC_REGISTRY = {}


@app.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):
    doc_id = str(uuid.uuid4())

    pdf_path = Path(f"{doc_id}.pdf")
    pdf_path.write_bytes(await file.read())

    chunks = build_chunks(str(pdf_path))
    save_chunks(doc_id, chunks)

    DOC_REGISTRY[doc_id] = file.filename

    return {"doc_id": doc_id, "chunks": len(chunks)}


@app.post("/ask")
def ask(question: str, doc_id: str | None = None):
    if doc_id:
        chunks = load_chunks(doc_id)
    else:
        chunks = load_all_chunks()  # multi-doc mode

    top_chunks = retrieve_top_chunks(chunks, question)
    context = build_context(top_chunks)
    answer = ask_llm(context, question)

    return {
        "question": question,
        "answer": answer,
        "sources": [{"page": c["page"]} for c in top_chunks]
    }
