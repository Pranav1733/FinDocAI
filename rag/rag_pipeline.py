from rag.prepare_corpus import get_all_chunks
from rag.vector_store import VectorStore
from rag.llm_answer import generate_answer


class RAGPipeline:
    def __init__(self):
        self.chunks = get_all_chunks()
        self.vs = VectorStore()
        self.vs.build_index(self.chunks)

    def ask(self, question):
        retrieved = self.vs.search(question)
        context = "\n\n".join(retrieved)
        return generate_answer(context, question)

