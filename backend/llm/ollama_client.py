import ollama


def ask_llm(context: str, question: str) -> str:
    prompt = f"""
You are an AI assistant answering questions ONLY from the provided document context.

Rules:
- Use ONLY the information in the context
- If the answer is not present, say: "Not found in the document"
- Cite page numbers in your answer

Context:
{context}

Question:
{question}

Answer:
"""

    response = ollama.chat(
        model="llama3.2:3b",
        messages=[{"role": "user", "content": prompt}]
    )

    return response["message"]["content"]
