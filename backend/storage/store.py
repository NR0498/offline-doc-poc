import json
from pathlib import Path

DATA_DIR = Path("backend/storage/data")
DATA_DIR.mkdir(parents=True, exist_ok=True)


def save_chunks(doc_id: str, chunks: list[dict]):
    path = DATA_DIR / f"{doc_id}.json"
    path.write_text(json.dumps(chunks, indent=2))


def load_chunks(doc_id: str) -> list[dict]:
    path = DATA_DIR / f"{doc_id}.json"
    return json.loads(path.read_text())

def load_all_chunks():
    from pathlib import Path
    import json

    data_dir = Path("backend/storage/data")
    all_chunks = []

    for file in data_dir.glob("*.json"):
        chunks = json.loads(file.read_text())
        all_chunks.extend(chunks)

    return all_chunks
