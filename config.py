import os
from pathlib import Path

# Base Directory
BASE_DIR = Path(__file__).resolve().parent

# Analyzer Paths
ANALYZER_DIR = BASE_DIR / "analyzer"
OUTPUT_DIR = ANALYZER_DIR / "output"
FUNCTIONS_FILE = OUTPUT_DIR / "functions.json"
CLASSES_FILE = OUTPUT_DIR / "classes.json"
CALLS_FILE = OUTPUT_DIR / "calls.json"

# RAG Paths
RAG_DIR = BASE_DIR / "rag"
VECTOR_DB_DIR = BASE_DIR / "vector_db"
FAISS_INDEX_FILE = VECTOR_DB_DIR / "faiss.index"

# Embedding Model
# Using a small, fast model for local execution
EMBEDDING_MODEL_NAME = "all-MiniLM-L6-v2"
EMBEDDING_DIMENSION = 384

# LLM Configuration (Placeholder for OpenAI/Local)
from dotenv import load_dotenv
load_dotenv()

LLM_PROVIDER = os.getenv("LLM_PROVIDER", "openai")  # "openai" or "groq"
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
OPENAI_MODEL = "gpt-3.5-turbo"

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GROQ_MODEL = "llama-3.3-70b-versatile"

# Analysis Config
EXCLUDED_DIRS = {".git", "__pycache__", "venv", "env", "node_modules", "tests"}
EXCLUDED_FILES = {"setup.py", "conftest.py"}
