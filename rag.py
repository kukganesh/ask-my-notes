from pathlib import Path
from loader import load_chunks
from retrieve import top_chunks
from llm import ask_llm

NOTES = Path(__file__).resolve().parent / "notes"

def answer_question(question, expectation=""):
    chunks = load_chunks(NOTES)
    best = top_chunks(question, chunks, k=5)
    listStr = []
    for chunk in best :
        listStr.append(f"[{chunk['source']} \n {chunk['text']}]")

    context = "\n\n".join(listStr)        
    prompt = f"""Answer the question using only the notes below.
    If the answer is not in the notes, say you don't know.

    NOTES:
    {context}

    QUESTION: {question}

    EXPECTATIONS : {expectation}

    Answer once, then stop. Do not add disclaimers unless its very important
    """
    answer = ask_llm(prompt)
    sources = []
    for chunk in best:
        if chunk["source"] not in sources:
            sources.append(chunk["source"])
    return {"answer": answer, "sources": sources}