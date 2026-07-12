from pathlib import Path
from pydantic import BaseModel, Field
from langchain_community.document_loaders import UnstructuredFileLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings, ChatOllama

# Step 1: Define a structured schema for the LLM classifier
class DocumentClassification(BaseModel):
    document_type: str = Field(
        description="The category of the document. Examples: 'payslip', 'bill', 'contract', 'resume', 'cover_letter'. If it fits nothing else, use 'other'."
    )
    justification: str = Field(
        description="A short 1-sentence reason why you classified it this way."
    )

# Initialize our classification model (using zero temperature for accuracy)
classifier_llm = ChatOllama(model="llama3.2:3b", temperature=0).with_structured_output(DocumentClassification)


def llm_classify(content_sample: str) -> str:
    """Sends a snippet of the document text to the LLM for classification."""
    if not content_sample.strip():
        return "other"
    
    prompt = f"""Analyze the following text snippet from the beginning of a document. 
Determine its classification type based strictly on its contents.

Text Snippet:
---
{content_sample}
---
"""
    try:
        # Run classification through the LLM
        prediction = classifier_llm.invoke(prompt)
        return prediction.document_type.lower().strip()
    except Exception as e:
        print(f"Failed to classify content via LLM: {e}")
        return "other"


def ingest_folder(folder: str, persist_dir: str):
    docs = []
    
    for path in Path(folder).rglob("*"):
        if not path.is_file():
            continue
            
        try:
            print(f"Loading {path.name}...")
            loaded = UnstructuredFileLoader(str(path)).load()
        except Exception as e:
            print(f"Skipping {path}: {e}")
            continue

        if not loaded:
            continue

        # Combine document pages into a text sample for the classifier
        full_text = "\n".join([d.page_content for d in loaded])
        content_sample = full_text[:2000] # Feed only the first 2,000 characters to keep it fast

        # Let the LLM read the text and classify it
        doc_type = llm_classify(content_sample)
        print(f"➔ LLM Classified {path.name} as: '{doc_type}'")

        # Apply metadata tracking to the loaded components
        for d in loaded:
            d.metadata["filename"] = path.name
            d.metadata["document_type"] = doc_type
            
        docs.extend(loaded)

    # Step 2: Split your text into search chunks
    splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=100)
    chunks = splitter.split_documents(docs)

    # Step 3: Embed and index inside Chroma
    print(f"\nEmbedding {len(chunks)} chunks into Chroma DB...")
    embeddings = OllamaEmbeddings(model="nomic-embed-text")
    vectordb = Chroma.from_documents(chunks, embeddings, persist_directory=persist_dir)
    
    print("Ingestion complete!")
    return len(chunks)