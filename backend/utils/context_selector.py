def select_context(chunks: list[dict], question: str, max_chunks: int = 3) -> str:
    # naive but effective keyword match
    keywords = question.lower().split()

    scored = []
    for c in chunks:
        score = sum(1 for k in keywords if k in c["text"].lower())
        scored.append((score, c["text"], c["page"]))

    scored.sort(reverse=True, key=lambda x: x[0])

    selected = scored[:max_chunks]

    context = ""
    for _, text, page in selected:
        context += f"\n(Page {page})\n{text}\n"

    return context.strip()
