import ast
from typing import Dict, List, Any

class CallExtractor(ast.NodeVisitor):
    def __init__(self, filename: str):
        self.filename = filename
        self.calls: List[Dict[str, Any]] = []
        self.current_function = "global"
        self.current_class = None

    def visit_FunctionDef(self, node: ast.FunctionDef):
        prev_func = self.current_function
        self.current_function = node.name
        self.generic_visit(node)
        self.current_function = prev_func

    def visit_ClassDef(self, node: ast.ClassDef):
        prev_class = self.current_class
        self.current_class = node.name
        self.generic_visit(node)
        self.current_class = prev_class

    def visit_Call(self, node: ast.Call):
        callee_name = self._get_callee_name(node.func)
        
        if callee_name:
            call_info = {
                "caller_filename": self.filename,
                "caller_function": self.current_function,
                "caller_class": self.current_class,
                "callee_name": callee_name,
                "lineno": node.lineno
            }
            self.calls.append(call_info)
        
        self.generic_visit(node)

    def _get_callee_name(self, node):
        if isinstance(node, ast.Name):
            return node.id
        elif isinstance(node, ast.Attribute):
            # Capture obj.method
            value_name = self._get_callee_name(node.value)
            if value_name:
                return f"{value_name}.{node.attr}"
            return node.attr
        return None
