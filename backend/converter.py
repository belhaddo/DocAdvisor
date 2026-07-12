from pathlib import Path
from markitdown import MarkItDown
from langchain_core.documents import Document

class DocumentConverter:
    def __init__(self):
        self.md_engine = MarkItDown()

    def to_langchain_doc(self, file_path: Path, root_folder: Path) -> Document:
        """Parses complex documents to clean markdown and converts them into LangChain items."""
        try:
            conversion = self.md_engine.convert(str(file_path))
            return Document(
                page_content=conversion.text_content,
                metadata={
                    "filename": file_path.name,
                    "original_path": str(file_path.relative_to(root_folder))
                }
            )
        except Exception as e:
            print(f"❌ MarkItDown failed conversion on {file_path.name}: {e}")
            raise e