import json
from typing import List, Dict
from mini_erp_ai.config import FUNCTIONS_FILE

class BusinessRuleExtractor:
    def __init__(self):
        self.functions = self._load_functions()

    def _load_functions(self):
        try:
            with open(FUNCTIONS_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except FileNotFoundError:
            return []

    def extract_rules(self, keyword: str = "tax") -> List[Dict]:
        """
        Heuristic: Find functions containing keywords and 'if' statements 
        suggesting business logic.
        """
        candidates = []
        for func in self.functions:
            code = func['code_snippet']
            # Simple heuristic: contains keyword AND 'if' or 'return'
            if keyword.lower() in code.lower() and ("if " in code or "return " in code):
                candidates.append({
                    "function": func['name'],
                    "filename": func['filename'],
                    "preview": code[:200] + "..."
                })
        return candidates
