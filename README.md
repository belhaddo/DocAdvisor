# DocAdvisor: Local Semantic Document RAG Engine

DocAdvisor is an intelligent document processing engine that extracts, classifies, and indexes heterogeneous paperwork (PDFs, Office docs, logs, CSVs) entirely locally. It structures incoming files into markdown syntax via layout-aware extraction and runs local embeddings and inference to perform precise semantic retrievals.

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
```

### 2. Environment Configuration
The application natively reads its runtime parameters from a `.env` file located inside the root project directory. 

Create a `.env` file in your root workspace:
```text
DOCS_PATH=#populate me
CHROMA_PATH=./chroma_db
API_KEY=#populate me
```
---

## 🚀 Getting Started & Execution Guide

Follow this sequence to spin up your local RAG environment, process your knowledge base documents, and query your AI agent.

### Step 1: Start the Local LLM Backend (Ollama)
Ensure your local inference engine is up and running in the background before continuing:
```bash
ollama run llama3.2:3b
```

### Step 2: Ingest and Vectorize Documents
Place your operational assets (PDFs, Markdown logs, or Word documents) inside your configured directory path (e.g., `./sample-docs`). Run the pipeline engine module to parse, chunk, and index them into your Chroma database:

```bash
python -m backend.pipeline
```

## 💡 How to Utilize and Query Your App

While your Uvicorn server workspace remains active, open a separate terminal tab or window to interact with your data.

### Method A: Interactive Swagger API Dashboard (Recommended)
FastAPI auto-generates a built-in visual playground for testing execution routes:
1. Open your web browser and navigate to: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
2. Click the green **Authorize** lock button at the top right of the screen.
3. Paste your configured authorization token value (e.g., `dev-secret-key`) and submit.
4. Expand the `/api/query` path, click **Try it out**, type your question inside the `q` parameter, and click **Execute**.

### Method B: Native Terminal Requests (`curl`)
You can query your document agent directly from any standard terminal window. Ensure that your header token exactly matches your active `.env` properties layout:

```bash
curl -G "http://127.0.0.1:8000/api/query"   --data-urlencode "q=What is my notice period?"   -H "x-api-key: dev-secret-key"
```

#### ⚠️ Troubleshooting: "Invalid global security validation."
If you receive a `403` validation error response:
1. **Check Header Names**: Ensure your API is parsing standard headers. Some applications define it as `x-api-key` or `api_key`. Match the header key `-H` to the exact implementation variable setup inside your `api/main.py`.
2. **Check Key Value Spaces**: Ensure your `.env` string values do not accidentally contain trailing whitespaces or surrounding quote markers.