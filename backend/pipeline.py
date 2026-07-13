from pathlib import Path
from backend.config import settings
from backend.converter import DocumentConverter
from backend.classifier import DocumentClassifier
from backend.vector_store import VectorStoreManager

def run_ingestion_pipeline():
    print("🚀 Initializing Ingestion Components...")
    converter = DocumentConverter()
    classifier = DocumentClassifier()
    store = VectorStoreManager()
    
    processed_docs = []
    input_folder = Path(settings.docs_path)

    if not input_folder.exists():
        input_folder.mkdir(parents=True, exist_ok=True)
        print(f"Created landing folder at: {input_folder}. Place documents here.")
        return

    # Deep recursive check flattens arbitrary directory tree hierarchies natively
    for file_path in input_folder.rglob("*"):
        if not file_path.is_file() or file_path.name.startswith(".") or  file_path.name.startswith("~$"):
            continue
            
        print(f"\n📂 Processing target: {file_path.name}")
        try:
            doc = converter.to_langchain_doc(file_path, input_folder)
            doc_type = classifier.predict_type(doc.page_content)
            
            # Enrich document metadata tags for search filter lookups later
            doc.metadata["document_type"] = doc_type
            print(f"🏷️  Assigned classification: {doc_type}")
            
            processed_docs.append(doc)
        except Exception:
            continue

    if processed_docs:
        total_chunks = store.save_documents(processed_docs)
        print(f"\n✅ Indexing complete. Committed {total_chunks} blocks to Chroma database.")
    else:
        print("\nℹ️ Ingestion run skipped: No valid tracking files detected.")

if __name__ == "__main__":
    run_ingestion_pipeline()