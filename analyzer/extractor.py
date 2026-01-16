import ast
from typing import Dict, List, Any

class CodeExtractor(ast.NodeVisitor):
    def __init__(self, filename: str):
        self.filename = filename
        self.functions: List[Dict[str, Any]] = []
        self.classes: List[Dict[str, Any]] = []
        self.current_class = None

    def visit_FunctionDef(self, node: ast.FunctionDef):
        # Determine scope (global or method)
        scope = self.current_class if self.current_class else "global"
        
        # Get docstring
        docstring = ast.get_docstring(node) or ""
        
        # Get arguments
        args = [arg.arg for arg in node.args.args]
        
        func_info = {
            "name": node.name,
            "filename": self.filename,
            "lineno": node.lineno,
            "end_lineno": node.end_lineno,
            "scope": scope,
            "args": args,
            "docstring": docstring,
            "code_snippet": self._get_source_segment(node)
        }
        
        self.functions.append(func_info)
        
        # Continue visiting children (for nested functions, etc.)
        self.generic_visit(node)

    def visit_ClassDef(self, node: ast.ClassDef):
        prev_class = self.current_class
        self.current_class = node.name
        
        docstring = ast.get_docstring(node) or ""
        bases = [base.id for base in node.bases if isinstance(base, ast.Name)]
        
        class_info = {
            "name": node.name,
            "filename": self.filename,
            "lineno": node.lineno,
            "end_lineno": node.end_lineno,
            "bases": bases,
            "docstring": docstring,
            "code_snippet": self._get_source_segment(node)
        }
        
        self.classes.append(class_info)
        
        self.generic_visit(node)
        self.current_class = prev_class

    def _get_source_segment(self, node):
        # Placeholder: In a real implementation, we'd read the file lines
        # But here we might not have the source loaded in the visitor easily 
        # unless we pass it. For now, we'll store line numbers and 
        # extraction will happen at the analyzer level or we pass source code to init.
        return f"{node.lineno}-{node.end_lineno}" 

class SourceCodeExtractor(CodeExtractor):
    def __init__(self, filename: str, source_code: str):
        super().__init__(filename)
        self.source_code = source_code.splitlines()

    def _get_source_segment(self, node):
        try:
            # Adjust for 0-based indexing
            start = node.lineno - 1
            end = node.end_lineno
            return "\n".join(self.source_code[start:end])
        except Exception:
            return ""
