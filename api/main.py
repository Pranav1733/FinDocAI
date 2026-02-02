# api/main.py
from fastapi import FastAPI
from pydantic import BaseModel
from rag.qa_engine import QASystem

app = FastAPI(title="FinDocAI")

# Initialize QA engine once
qa_system = QASystem(vector_store_path="rag/vector_store_index")

class AskRequest(BaseModel):
    question: str

class AskResponse(BaseModel):
    answer: str

@app.get("/")
def root():
    return {"message": "FinDocAI API is running"}

@app.post("/ask", response_model=AskResponse)
def ask(req: AskRequest):
    answer = qa_system.ask(req.question)
    return {"answer": answer}
