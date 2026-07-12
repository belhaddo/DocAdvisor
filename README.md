# DocAdvisor: Local Semantic Document RAG Engine

DocAdvisor is an intelligent document processing engine that extracts, classifies, and indexes heterogenous paperwork (PDFs, Office docs, logs, CSVs) entirely locally. It structures incoming files into markdown syntax via layout-aware extraction and runs local embeddings and inference to perform precise semantic retrievals.

---

## 💻 Technical Capabilities
* **Layout-Preserving Content Ingestion**: Integrates Microsoft's `markitdown` engine for structural parsing of tables, headings, and data frames.
* **Deterministic Inference Classification**: Leverages local structured JSON schemas to tag and categorize files natively before vector database commitments.
* **Granular Text Vectorization**: Slices documents using an overlap strategy to safely preserve inline markdown structures within local vector blocks.
* **Secure Sandbox Framework**: Serves semantic lookups through an API validation gateway without cloud data dependencies.

---

## 🛠️ Infrastructure Setup

### 1. Prerequisites
Ensure you have the following frameworks deployed locally:
* **Python**: Version `3.10` or higher.
* **Ollama Runtime**: Local inference backend server active.
* **Ollama Models Required**:
  * Text Embeddings: `nomic-embed-text`
  * Vector Inference LLM: `llama3.2:3b`

To seed the local models inside your active Ollama environment:
```bash
ollama pull nomic-embed-text
ollama pull llama3.2:3b