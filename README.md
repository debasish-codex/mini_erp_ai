# Mini ERP AI

A production-ready **AI Code Intelligence System** for analyzing large Python ERP codebases. It uses **AST parsing** and **RAG (Retrieval-Augmented Generation)** to provide code-grounded answers to natural language queries.

Now powered by **Groq** (Llama 3) for lightning-fast inference! ⚡

---

## 🚀 Capabilities

- **Deep Static Analysis**: Uses Python's `ast` module to extract functions, classes, and call graphs.
- **Semantic Search**: Chunks code logic and indexes it using **FAISS**.
- **RAG Pipeline**: Retrieves relevant code snippets to answer questions like *"Where is tax calculated?"*.
- **Traceability**: Answers include file paths and function names.

---

## 📥 Inputs & 📤 Outputs

### 1. Analysis Phase
**Input:** A folder path containing Python source code (e.g., `./my_erp_project`).
**Output:** 
- `analyzer/output/*.json`: Structured metadata of functions, classes, and call graphs.
- `vector_db/faiss.index`: A vector database allowing semantic search.

### 2. Query Phase
**Input:** A natural language question (e.g., *"How does the system calculate VAT?"*).
**Output:** A detailed explanation citing specific files and functions.

#### Example Interaction:
> **User:** "How does the chunker work?"
>
> **AI:** "The chunker logic is found in `rag/chunker.py`.
> It uses the `SemanticChunker` class to iterate through extracted functions and classes.
> Key method: `create_chunks()` converts metadata into text blocks for vectorization."

---

## 🏗 Architecture

```mermaid
graph TD
    A[User Query] --> B[App / CLI]
    B --> C{RAG Engine}
    C -->|Retrieve| D[FAISS Vector DB]
    D -->|Return Chunks| C
    C -->|Context + Query| E[LLM (Groq / OpenAI)]
    E -->|Answer| B
    
    subgraph "Analysis Phase"
    F[Source Code] --> G[AST Analyzer]
    G --> H[Metadata JSONs]
    H --> I[Semantic Chunker]
    I --> J[Embeddings Model]
    J --> D
    end
```

---

## 🛠 Setup & Usage

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Configure API Keys
Create a `.env` file in the root directory:
```env
LLM_PROVIDER=groq
GROQ_API_KEY=gsk_...
# OR
LLM_PROVIDER=openai
OPENAI_API_KEY=sk-...
```

### 3. Analyze Your Code
Run this **once** to build the index:
```bash
python app.py --analyze ./
```

### 4. Ask Questions
```bash
python app.py --ask "Where is the invoice validation logic?"
```

---

## � Project Structure

| Folder | Description |
|--------|-------------|
| **`analyzer/`** | **The "Eyes"**: Parses code using AST. Extracts functions, classes, and relationships. |
| **`rag/`** | **The "Brain"**: Chunks code, stores vectors in FAISS, and retrieves context for the LLM. |
| **`tools/`** | **The "Hands"**: Helper scripts for tracing workflows and business rules. |
| **`vector_db/`** | **The "Memory"**: Stores the FAISS index and metadata for search. |
| `app.py` | The main CLI interface. |
| `config.py` | Configuration for paths and API keys. |

---

*Built for Python ERP Codebase Intelligence.*
