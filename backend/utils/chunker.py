def chunk_text(text: str, max_chars: int = 1200) -> list[str]:
    chunks = []
    current = ""

    for line in text.split("\n"):
        if len(current) + len(line) > max_chars:
            chunks.append(current.strip())
            current = ""
        current += line + " "

    if current.strip():
        chunks.append(current.strip())

    return chunks
