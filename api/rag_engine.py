from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings, ChatOllama
from backend.config import settings

class RAGEngine:
    def __init__(self):
        self.embeddings = OllamaEmbeddings(model="nomic-embed-text")
        self.db = Chroma(
            persist_directory=settings.chroma_path,
            embedding_function=self.embeddings
        )
        # Using a slight temperature to give the local model analytical flexibility
        self.llm = ChatOllama(model="llama3.2:3b", temperature=0.2)

    def ask(self, query: str) -> str:
        """Retrieves contexts from structural vector paths and calculates responses."""
        # Top 5 chunks provides enough numerical table arrays for multi-doc aggregation queries
        matching_chunks = self.db.similarity_search(query, k=5)
        
        if not matching_chunks:
            return "No background intelligence matching your query parameters could be found locally."

        # Compile information arrays paired with origin source metadata tracing parameters
        context_blocks = []
        for chunk in matching_chunks:
            meta = chunk.metadata
            origin = f"File: {meta.get('filename')} | Type: {meta.get('document_type')}"
            context_blocks.append(f"[{origin}]\n{chunk.page_content}")
            
        context_str = "\n\n---\n\n".join(context_blocks)

        system_prompt = f"""You are DocAdvisor, a secure private assistant. 
Answer the question using ONLY the data chunks appended below.
If mathematical aggregates or billing calculations are requested (e.g., averages or totals), calculate them precisely using the numbers available in the text.

Verified Document Context:
=================================
{context_str}
=================================

Question: {query}
Answer:"""

        response = self.llm.invoke(system_prompt)
        return response.content