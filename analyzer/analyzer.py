import os
import ast
import json
import logging
from pathlib import Path
from typing import List, Dict

from mini_erp_ai.config import (
    ANALYZER_DIR, 
    OUTPUT_DIR, 
    FUNCTIONS_FILE, 
    CLASSES_FILE, 
    CALLS_FILE,
    EXCLUDED_DIRS,
    EXCLUDED_FILES
)
from mini_erp_ai.analyzer.extractor import SourceCodeExtractor
from mini_erp_ai.analyzer.relationships import CallExtractor

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class CodebaseAnalyzer:
    def __init__(self, root_dir: str):
        self.root_dir = Path(root_dir)
        self.functions = []
        self.classes = []
        self.calls = []

    def analyze(self):
        logger.info(f"Starting analysis of {self.root_dir}")
        
        for root, dirs, files in os.walk(self.root_dir):
            # Modify dirs in-place to skip excluded directories
            dirs[:] = [d for d in dirs if d not in EXCLUDED_DIRS]
            
            for file in files:
                if file.endswith(".py") and file not in EXCLUDED_FILES:
                    file_path = Path(root) / file
                    self._analyze_file(file_path)

        self._save_results()
        logger.info("Analysis complete.")

    def _analyze_file(self, file_path: Path):
        try:
            with open(file_path, "r", encoding="utf-8") as f:
                source_code = f.read()
            
            tree = ast.parse(source_code)
            rel_path = str(file_path.relative_to(self.root_dir))
            
            # Extract Definitions
            extractor = SourceCodeExtractor(rel_path, source_code)
            extractor.visit(tree)
            self.functions.extend(extractor.functions)
            self.classes.extend(extractor.classes)
            
            # Extract Relationships
            relationship_extractor = CallExtractor(rel_path)
            relationship_extractor.visit(tree)
            self.calls.extend(relationship_extractor.calls)
            
        except Exception as e:
            logger.error(f"Error analyzing {file_path}: {e}")

    def _save_results(self):
        OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
        
        with open(FUNCTIONS_FILE, "w", encoding="utf-8") as f:
            json.dump(self.functions, f, indent=2)
            
        with open(CLASSES_FILE, "w", encoding="utf-8") as f:
            json.dump(self.classes, f, indent=2)
            
        with open(CALLS_FILE, "w", encoding="utf-8") as f:
            json.dump(self.calls, f, indent=2)

if __name__ == "__main__":
    # Example usage
    analyzer = CodebaseAnalyzer(os.getcwd())
    analyzer.analyze()
