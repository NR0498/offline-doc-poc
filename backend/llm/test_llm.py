import ollama

response = ollama.chat(
    model='llama3.2:3b',
    messages=[
        {'role': 'user', 'content': 'Summarize artificial intelligence in one sentence.'}
    ]
)

print(response['message']['content'])
