from fastapi import FastAPI
from pydantic import BaseModel

from loader import load_text_file
from chunker import split_by_sections
from embedding import create_embeddings
from vector_store import VectorStore
from rag import ask_rag

app = FastAPI()


data = load_text_file()

chunks = split_by_sections(data)

embeddings = create_embeddings(chunks)

vector_store = VectorStore()

vector_store.add(chunks, embeddings)

print("FAISS vector store ready!")



class QuestionRequest(BaseModel):
    question: str


@app.post("/ask")
def ask_question(request: QuestionRequest):

    answer = ask_rag(request.question, vector_store)

    return {
        "question": request.question,
        "answer": answer
    }



@app.get("/")
def home():
    return {"message": "RAG API is running"}