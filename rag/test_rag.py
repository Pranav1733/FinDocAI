from rag.rag_pipeline import RAGPipeline

rag = RAGPipeline()

question = "Summarize the company's financial performance"
answer = rag.ask(question)

print("\nANSWER:\n")
print(answer)
