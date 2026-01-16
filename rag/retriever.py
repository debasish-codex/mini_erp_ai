from typing import List, Dict, Any
from mini_erp_ai.rag.vector_store import VectorStore

class CodeRetriever:
    def __init__(self):
        self.vector_store = VectorStore()
        if not self.vector_store.load():
            # If not loaded, we might need to index first, but for now just warn
            print("Warning: Vector store not found. Please run analysis first.")

    def retrieve(self, query: str, k: int = 5) -> List[Dict[str, Any]]:
        return self.vector_store.search(query, k=k)
