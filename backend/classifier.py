from pydantic import BaseModel, Field
from langchain_ollama import ChatOllama

class DocumentClassification(BaseModel):
    document_type: str = Field(
        description="Must be strictly one of these labels: 'payslip', 'bill', 'contract', 'resume', 'cover_letter', or 'other'."
    )
    justification: str = Field(description="A concise reason why you extracted this specific label.")

class DocumentClassifier:
    def __init__(self):
        # Local model locked to 0 temperature to enforce predictable category profiles
        llm = ChatOllama(model="llama3.2:3b", temperature=0)
        self.structured_llm = llm.with_structured_output(DocumentClassification, method="json_schema")

    def predict_type(self, text_content: str) -> str:
        """Analyzes header text chunks to categorize the file semantics."""
        if not text_content.strip():
            return "other"

        # Slicing keeps context window bounds optimal for local memory
        sample = text_content[:2000]
        prompt = f"""You are an administrative document triage agent. 
Examine the following text sample extracted from a personal file and classify its document type.

Text Snippet:
---
{sample}
---"""
        try:
            result = self.structured_llm.invoke(prompt)
            # Enforce matching bounds to keep metadata keys safe
            extracted_label = result.document_type.lower().strip()
            valid_labels = {"payslip", "bill", "contract", "resume", "cover_letter"}
            return extracted_label if extracted_label in valid_labels else "other"
        except Exception as e:
            print(f"⚠️ Metadata classifier inference failure: {e}")
            return "other"