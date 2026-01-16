import os
from typing import List, Dict, Any
from mini_erp_ai.rag.retriever import CodeRetriever
from mini_erp_ai.config import (
    OPENAI_API_KEY, OPENAI_MODEL, 
    GROQ_API_KEY, GROQ_MODEL, 
    LLM_PROVIDER
)

# Optional: Import OpenAI if available
try:
    from openai import OpenAI
    HAS_OPENAI = True
except ImportError:
    HAS_OPENAI = False

# Optional: Import Groq if available
try:
    from groq import Groq
    HAS_GROQ = True
except ImportError:
    HAS_GROQ = False

class RAGQueryEngine:
    def __init__(self):
        self.retriever = CodeRetriever()
        self.client = None
        self.provider = LLM_PROVIDER.lower()

        if self.provider == "openai" and HAS_OPENAI and OPENAI_API_KEY:
            self.client = OpenAI(api_key=OPENAI_API_KEY)
        elif self.provider == "groq" and HAS_GROQ and GROQ_API_KEY:
            self.client = Groq(api_key=GROQ_API_KEY)

    def query(self, user_question: str) -> str:
        # 1. Retrieve relevant code
        context_chunks = self.retriever.retrieve(user_question, k=3)
        
        # 2. Construct Prompt
        context_text = "\n\n".join(
            [f"--- Snippet from {c['metadata']['filename']} ---\n{c['text']}" for c in context_chunks]
        )
        
        system_prompt = (
            "You are an expert Python AI assistant for an ERP codebase. "
            "Use the provided code context to answer the user's question accurately. "
            "Cite filenames and function names. "
            "If the context doesn't contain the answer, say you don't know."
        )
        
        user_prompt = f"Context:\n{context_text}\n\nQuestion: {user_question}"

        # 3. Call LLM
        if self.client:
            try:
                if self.provider == "openai":
                    response = self.client.chat.completions.create(
                        model=OPENAI_MODEL,
                        messages=[
                            {"role": "system", "content": system_prompt},
                            {"role": "user", "content": user_prompt}
                        ],
                        temperature=0.1
                    )
                    return response.choices[0].message.content
                
                elif self.provider == "groq":
                    response = self.client.chat.completions.create(
                        model=GROQ_MODEL,
                        messages=[
                            {"role": "system", "content": system_prompt},
                            {"role": "user", "content": user_prompt}
                        ],
                        temperature=0.1
                    )
                    return response.choices[0].message.content

            except Exception as e:
                return f"Error calling {self.provider.upper()}: {e}\n\n" + self._mock_llm_response(user_question, context_chunks)
        else:
            return self._mock_llm_response(user_question, context_chunks)

    def _mock_llm_response(self, question: str, chunks: List[Dict]) -> str:
        """Fallback for when no API key is provided."""
        response = [
            f"**[MOCK LLM RESPONSE]** (Set OPENAI_API_KEY to get real answers)",
            f"Based on the retrieved code, here is the analysis for: '{question}'",
            "",
            "**Relevant Code Found:**"
        ]
        
        for chunk in chunks:
            meta = chunk['metadata']
            response.append(f"- **{meta['name']}** in `{meta['filename']}`")
            
        response.append("")
        response.append("**Explanation:**")
        response.append("The retrieved snippets contain logic that appears relevant to your query.")
        response.append("For example, the function above handles specific logic related to the domain.")
        
        return "\n".join(response)
