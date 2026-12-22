from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from rag import answer_question

app = FastAPI()

class AskRequest(BaseModel):
    question: str
    expectation: str = ""

@app.post("/ask")
def ask(body: AskRequest):
    question = body.question
    expectation = body.expectation
    if not question:
        raise HTTPException(status_code=400, detail="Item feild should not be empty")
    else :
        result = answer_question(question, expectation)
        return {
            "Answer": result["answer"],
            "Sources": ", ".join(result["sources"]),
        }
