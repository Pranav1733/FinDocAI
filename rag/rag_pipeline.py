from rag.vector_store import VectorStore
from rag.llm_answer import generate_answer
from rag.prepare_corpus import get_all_chunks


class RAGPipeline:
    def __init__(self):
        # 1. Load and chunk documents
        chunks = get_all_chunks()

        # 2. Build vector index
        self.vector_store = VectorStore()
        self.vector_store.build_index(chunks)

    def ask(self, question: str) -> str:
        # 3. Retrieve relevant chunks
        retrieved_chunks = self.vector_store.search(question, top_k=3)

        # 4. Build context
        context = "\n".join(retrieved_chunks)

        # 5. Generate answer
        answer = generate_answer(context, question)

        return answer
