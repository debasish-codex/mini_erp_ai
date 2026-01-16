import os
import json
import faiss
import numpy as np
import pickle
from typing import List, Dict, Any
from sentence_transformers import SentenceTransformer
from mini_erp_ai.config import FAISS_INDEX_FILE, VECTOR_DB_DIR, EMBEDDING_MODEL_NAME

METADATA_FILE = VECTOR_DB_DIR / "metadata.pkl"

class VectorStore:
    def __init__(self):
        self.model = SentenceTransformer(EMBEDDING_MODEL_NAME)
        self.index = None
        self.metadata = []
        
        if not VECTOR_DB_DIR.exists():
            VECTOR_DB_DIR.mkdir(parents=True)

    def create_index(self, chunks: List[Dict[str, Any]]):
        texts = [chunk["text"] for chunk in chunks]
        self.metadata = [chunk for chunk in chunks] # Store full chunk info as metadata
        
        embeddings = self.model.encode(texts)
        dimension = embeddings.shape[1]
        
        self.index = faiss.IndexFlatL2(dimension)
        self.index.add(np.array(embeddings).astype('float32'))
        
        self.save()

    def save(self):
        faiss.write_index(self.index, str(FAISS_INDEX_FILE))
        with open(METADATA_FILE, "wb") as f:
            pickle.dump(self.metadata, f)

    def load(self):
        if FAISS_INDEX_FILE.exists() and METADATA_FILE.exists():
            self.index = faiss.read_index(str(FAISS_INDEX_FILE))
            with open(METADATA_FILE, "rb") as f:
                self.metadata = pickle.load(f)
            return True
        return False

    def search(self, query: str, k: int = 5) -> List[Dict[str, Any]]:
        if not self.index:
            raise Exception("Index not loaded. Call load() or create_index() first.")
            
        query_vector = self.model.encode([query])
        distances, indices = self.index.search(np.array(query_vector).astype('float32'), k)
        
        results = []
        for i, idx in enumerate(indices[0]):
            if idx < len(self.metadata) and idx >= 0:
                result = self.metadata[idx].copy()
                result["score"] = float(distances[0][i])
                results.append(result)
                
        return results
