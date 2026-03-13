import os
import numpy as np
import faiss
from models.embeddings import get_embeddings_batch, get_embedding
from config.config import DOCUMENTS_FOLDER

class RAGSystem:
    def __init__(self):
        self.documents = []
        self.index = None
        self.embeddings = None
        
    def load_documents(self, folder=DOCUMENTS_FOLDER):
        """Load all text documents from folder"""
        self.documents = []
        
        if not os.path.exists(folder):
            os.makedirs(folder)
            return self.documents
        
        for file in os.listdir(folder):
            if file.endswith(".txt"):
                try:
                    with open(os.path.join(folder, file), "r", encoding="utf-8") as f:
                        content = f.read()
                        # Split into chunks for better retrieval
                        chunks = self._chunk_text(content, chunk_size=500)
                        for chunk in chunks:
                            self.documents.append({
                                "file": file,
                                "content": chunk
                            })
                except Exception as e:
                    print(f"Error loading {file}: {e}")
        
        return self.documents
    
    def _chunk_text(self, text, chunk_size=500, overlap=50):
        """Split text into overlapping chunks"""
        chunks = []
        for i in range(0, len(text), chunk_size - overlap):
            chunk = text[i:i + chunk_size]
            if len(chunk.strip()) > 10:
                chunks.append(chunk)
        return chunks
    
    def build_index(self):
        """Build FAISS index from documents"""
        if not self.documents:
            return False
        
        try:
            # Get embeddings for all documents
            texts = [doc["content"] for doc in self.documents]
            embeddings = get_embeddings_batch(texts)
            
            if embeddings is None:
                return False
            
            self.embeddings = embeddings.astype('float32')
            
            # Create FAISS index
            dimension = self.embeddings.shape[1]
            self.index = faiss.IndexFlatL2(dimension)
            self.index.add(self.embeddings)
            
            return True
        except Exception as e:
            print(f"Error building index: {e}")
            return False
    
    def retrieve(self, query, k=3):
        """Retrieve top-k similar documents"""
        if self.index is None or not self.documents:
            return []
        
        try:
            query_embedding = get_embedding(query)
            if query_embedding is None:
                return []
            
            query_embedding = np.array([query_embedding]).astype('float32')
            
            D, I = self.index.search(query_embedding, min(k, len(self.documents)))
            
            results = []
            for idx in I[0]:
                if idx >= 0 and idx < len(self.documents):
                    results.append(self.documents[idx]["content"])
            
            return results
        except Exception as e:
            print(f"Error retrieving documents: {e}")
            return []

# Global RAG instance
rag_system = RAGSystem()