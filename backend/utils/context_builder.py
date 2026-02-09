def build_context(chunks: list[dict]) -> str:
    context = ""
    for c in chunks:
        context += f"\n(Page {c['page']})\n{c['text']}\n"
    return context.strip()
