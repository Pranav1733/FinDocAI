from rag.prepare_corpus import get_all_chunks
from rag.vector_store import VectorStore

chunks = get_all_chunks()

vs = VectorStore()
vs.build_index(chunks)

query = "What is the company's revenue?"
results = vs.search(query)

print("\nTop Matches:\n")
for r in results:
    print("-" * 40)
    print(r)
