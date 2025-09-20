# FastAPI wrapper
# src/app.py
import os
from fastapi import FastAPI
from pydantic import BaseModel
from src.qa import make_qa  # relative import assumes package layout; you may adjust

app = FastAPI(title="RAG Chatbot")
qa = make_qa()

class Query(BaseModel):
    q: str

@app.post("/chat")
def chat(req: Query):
    answer = qa.run(req.q)
    return {"answer": answer}
