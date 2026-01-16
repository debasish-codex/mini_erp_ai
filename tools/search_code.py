import json
from typing import List, Dict
from mini_erp_ai.config import FUNCTIONS_FILE

class CodeSearcher:
    def __init__(self):
        self.functions = self._load_functions()

    def _load_functions(self):
        try:
            with open(FUNCTIONS_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except FileNotFoundError:
            return []

    def search_by_name(self, keyword: str) -> List[Dict]:
        return [f for f in self.functions if keyword.lower() in f['name'].lower()]

    def search_code_content(self, keyword: str) -> List[Dict]:
        return [f for f in self.functions if keyword.lower() in f['code_snippet'].lower()]
