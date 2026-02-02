# rag/embeddings.py
from sentence_transformers import SentenceTransformer

# Initialize the embedding model
model = SentenceTransformer('sentence-transformers/all-MiniLM-L6-v2')

def get_embedding(text: str, model=model):
    """
    Convert a string into an embedding vector.
    """
    return model.encode(text)
