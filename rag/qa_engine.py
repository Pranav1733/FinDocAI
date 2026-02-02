# rag/qa_engine.py
from rag.embeddings import get_embedding
from rag.vector_store import VectorStore
from sentence_transformers import SentenceTransformer
import openai  # optional, needed if you plan to call GPT
from typing import List

# Optional: set your OpenAI key
# openai.api_key = os.getenv("OPENAI_API_KEY")

class QASystem:
    def __init__(self, vector_store_path: str):
        self.vector_store = VectorStore(vector_store_path)
        self.embedding_model = SentenceTransformer('sentence-transformers/all-MiniLM-L6-v2')

    def retrieve_relevant_chunks(self, question: str, top_k: int = 5) -> List[str]:
        question_embedding = get_embedding(question, self.embedding_model)
        results = self.vector_store.similarity_search(question_embedding, top_k=top_k)
        return [r[0] for r in results]  # list of chunk texts

    def generate_answer(self, question: str, chunks: List[str]) -> str:
        context = "\n\n".join(chunks)
        prompt = f"Answer the question based on the following context:\n{context}\n\nQuestion: {question}\nAnswer:"

        # Example using OpenAI GPT
        """
        response = openai.Completion.create(
            engine="text-davinci-003",
            prompt=prompt,
            max_tokens=300,
            temperature=0.2
        )
        return response.choices[0].text.strip()
        """

        # Placeholder for testing without LLM
        return f"[ANSWER GENERATED HERE] Question: {question} | Context Length: {len(context)} chars"

    def ask(self, question: str) -> str:
        chunks = self.retrieve_relevant_chunks(question)
        answer = self.generate_answer(question, chunks)
        return answer
