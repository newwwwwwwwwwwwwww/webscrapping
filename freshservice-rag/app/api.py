from fastapi import APIRouter
from pydantic import BaseModel
from .rag import answer_query

router = APIRouter()

class Question(BaseModel):
    question: str

@router.get("/")
def health():
    return {"status": "Freshservice RAG running"}

@router.post("/ask")
def ask(req: Question):
    return {"answer": answer_query(req.question)}
