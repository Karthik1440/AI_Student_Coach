import numpy as np
from sentence_transformers import SentenceTransformer
from config.config import EMBEDDING_MODEL

# Load model globally
embedding_model = SentenceTransformer(EMBEDDING_MODEL)

def get_embedding(text):
    """Generate embedding for text"""
    try:
        embedding = embedding_model.encode(text, convert_to_numpy=True)
        return embedding
    except Exception as e:
        print(f"Error generating embedding: {e}")
        return None

def get_embeddings_batch(texts):
    """Generate embeddings for multiple texts"""
    try:
        embeddings = embedding_model.encode(texts, convert_to_numpy=True)
        return embeddings
    except Exception as e:
        print(f"Error generating batch embeddings: {e}")
        return None