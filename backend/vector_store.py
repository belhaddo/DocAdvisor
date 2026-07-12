from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings
from backend.config import settings

class VectorStoreManager:
    def __init__(self):
        self.embeddings = OllamaEmbeddings(model="nomic-embed-text")
        # Optimized chunk parameters to cleanly split markdown grids and paragraphs
        self.splitter = RecursiveCharacterTextSplitter(
            chunk_size=600,
            chunk_overlap=120,
            separators=["\n\n", "\n", " ", ""]
        )

    def save_documents(self, documents: list) -> int:
        """Splits raw text strings and indexes vector mappings directly to database files."""
        if not documents:
            return 0
        chunks = self.splitter.split_documents(documents)
        Chroma.from_documents(
            documents=chunks,
            embedding=self.embeddings,
            persist_directory=settings.chroma_path
        )
        return len(chunks)