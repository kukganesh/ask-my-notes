'''from pathlib import Path
from loader import load_chunks
from retrieve import top_chunks
from llm import ask_llm

question = input("Question: ")
expectation = input("What do u want the response to include: ")
chunks = load_chunks(Path(__file__).resolve().parent / "notes")
best = top_chunks(question, chunks, k=5)

listStr = []
for chunk in best :
    print(chunk["source"], chunk["text"][:40].replace("\n", " "))
    listStr.append(f"[{chunk['source']} \n {chunk['text']}]")

context = "\n\n".join(listStr)

prompt = f"""Answer the question using only the notes below.
If the answer is not in the notes, say you don't know.

NOTES:
{context}

QUESTION: {question}

EXPECTATIONS : {expectation}
"""

print(ask_llm(prompt))'''

from rag import answer_question

question = input("Question: ")
expectation = input("What do u want the response to include: ")
result = answer_question(question, expectation)
print(result["answer"])
print("Sources:", ", ".join(result["sources"]))