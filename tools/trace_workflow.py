import json
from typing import List, Dict, Set
from mini_erp_ai.config import CALLS_FILE

class WorkflowTracer:
    def __init__(self):
        self.calls = self._load_calls()

    def _load_calls(self):
        try:
            with open(CALLS_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except FileNotFoundError:
            return []

    def get_downstream_calls(self, function_name: str) -> List[Dict]:
        """Find what this function calls."""
        return [c for c in self.calls if c['caller_function'] == function_name]

    def get_upstream_callers(self, function_name: str) -> List[Dict]:
        """Find what calls this function."""
        return [c for c in self.calls if c['callee_name'] == function_name]

    def trace_chain(self, start_function: str, depth: int = 3) -> Dict:
        """Recursive trace."""
        if depth == 0:
            return {}
        
        calls = self.get_downstream_calls(start_function)
        chain = {}
        
        for call in calls:
            callee = call['callee_name']
            chain[callee] = self.trace_chain(callee, depth - 1)
            
        return chain
