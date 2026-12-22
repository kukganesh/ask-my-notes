from pathlib import Path
from loader import load_chunks
from retrieve import top_chunks
from llm import ask_llm

NOTES = Path(__file__).resolve().parent / "notes"

def answer_question(question, expectation=""):
    chunks = load_chunks(NOTES)
    best = top_chunks(question, chunks, k=5)
    # 1. build `context` from best (same code as in ask.py)
    listStr = []
    for chunk in best :
        listStr.append(f"[{chunk['source']} \n {chunk['text']}]")

    context = "\n\n".join(listStr)        
    # 2. build `prompt` (same code as in ask.py)
    prompt = f"""Answer the question using only the notes below.
    If the answer is not in the notes, say you don't know.

    NOTES:
    {context}

    QUESTION: {question}

    EXPECTATIONS : {expectation}

    Answer once, then stop. Do not add disclaimers unless its very important
    """
    # 3. answer = ask_llm(prompt)
    answer = ask_llm(prompt)
    # 4. sources = a list with each chunk's "source"
    sources = []
    for chunk in best:
        sources.append(chunk["source"])
    return {"answer": answer, "sources": sources}