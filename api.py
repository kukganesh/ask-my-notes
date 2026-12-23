from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from rag import answer_question

app = FastAPI()

class AskRequest(BaseModel):
    question: str = Field(min_length=1)
    expectation: str = ""

@app.post("/ask")
def ask(body: AskRequest):
    question = body.question
    expectation = body.expectation

    result = answer_question(question, expectation)
    return {
        "answer": result["answer"],
        "sources": result["sources"],
    }
