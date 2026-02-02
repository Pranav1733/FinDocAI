import subprocess


def generate_answer(context, question):
    prompt = f"""
You are a financial analyst assistant.

Context:
{context}

Question:
{question}

Answer clearly and concisely.
"""

    result = subprocess.run(
        ["ollama", "run", "mistral"],
        input=prompt,
        text=True,
        capture_output=True
    )

    return result.stdout
