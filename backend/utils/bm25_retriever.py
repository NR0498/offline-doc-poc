from rank_bm25 import BM25Okapi
import re


def tokenize(text: str):
    return re.findall(r"\w+", text.lower())


def build_bm25(chunks: list[dict]):
    corpus = [tokenize(c["text"]) for c in chunks]
    bm25 = BM25Okapi(corpus)
    return bm25


def retrieve_top_chunks(chunks: list[dict], question: str, top_k: int = 3):
    bm25 = build_bm25(chunks)
    query = tokenize(question)
    scores = bm25.get_scores(query)

    ranked = sorted(
        zip(scores, chunks),
        key=lambda x: x[0],
        reverse=True
    )

    return [chunk for score, chunk in ranked[:top_k] if score > 0]
