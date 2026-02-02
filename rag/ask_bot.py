import os
os.environ["PYTHONIOENCODING"] = "utf-8"

from rag.rag_pipeline import RAGPipeline


def main():
    rag = RAGPipeline()

    print("\nFinDocAI Interactive Q&A")
    print("Type your question below. Type 'exit' to quit.")

    while True:
        question = input("\nAsk a question: ").strip()

        if question.lower() == "exit":
            print("Exiting FinDocAI. 👋")
            break

        if not question:
            print("Please enter a valid question.")
            continue

        answer = rag.ask(question)
        print("\nANSWER:\n", answer)


if __name__ == "__main__":
    main()
