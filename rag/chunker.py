import json
from typing import List, Dict, Any
from mini_erp_ai.config import FUNCTIONS_FILE, CLASSES_FILE

class SemanticChunker:
    def __init__(self):
        self.chunks = []

    def load_data(self):
        self.functions = self._load_json(FUNCTIONS_FILE)
        self.classes = self._load_json(CLASSES_FILE)

    def _load_json(self, path) -> List[Dict]:
        try:
            with open(path, "r", encoding="utf-8") as f:
                return json.load(f)
        except FileNotFoundError:
            return []

    def create_chunks(self) -> List[Dict[str, Any]]:
        self.chunks = []
        
        # Chunk Functions
        for func in self.functions:
            text = (
                f"Function: {func['name']}\n"
                f"File: {func['filename']}\n"
                f"Scope: {func['scope']}\n"
                f"Docstring: {func['docstring']}\n"
                f"Code:\n{func['code_snippet']}"
            )
            self.chunks.append({
                "id": f"func_{func['filename']}_{func['name']}",
                "text": text,
                "metadata": {
                    "type": "function",
                    "name": func['name'],
                    "filename": func['filename'],
                    "lineno": func['lineno']
                }
            })

        # Chunk Classes
        for cls in self.classes:
            text = (
                f"Class: {cls['name']}\n"
                f"File: {cls['filename']}\n"
                f"Bases: {', '.join(cls['bases'])}\n"
                f"Docstring: {cls['docstring']}\n"
                f"Code:\n{cls['code_snippet']}"
            )
            self.chunks.append({
                "id": f"class_{cls['filename']}_{cls['name']}",
                "text": text,
                "metadata": {
                    "type": "class",
                    "name": cls['name'],
                    "filename": cls['filename'],
                    "lineno": cls['lineno']
                }
            })
            
        return self.chunks
