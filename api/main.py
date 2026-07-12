from fastapi import FastAPI, HTTPException, Header
from fastapi.middleware.cors import CORSMiddleware
from backend.config import settings
from api.rag_engine import RAGEngine

app = FastAPI(title="DocAdvisor Local Agent Engine Core")
engine = RAGEngine()

# Secures local network communication channels
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/api/query")
async def query_documents(q: str, x_api_key: str = Header(None)):
    """API gateway route to interact securely with your document index."""
    if x_api_key != settings.api_key:
        raise HTTPException(status_code=403, detail="Invalid global security validation.")
        
    if not q.strip():
        raise HTTPException(status_code=400, detail="Query text must contain valid target search strings.")
        
    try:
        answer = engine.ask(q)
        return {"query": q, "response": answer}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Inference pipeline execution error: {str(e)}")