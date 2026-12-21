from llm import ask_llm
from pathlib import Path

path = Path(__file__).resolve().parent / "notes" / "day19_notes.md"
with open(path,encoding="utf-8") as file :
    notes = file.read() 
question = "Which day is this note about, and what did I do on it?"
prompt = f"""Answer the question using only the notes below.
If the answer is not in the notes, say you don't know.

NOTES:
{notes}

QUESTION: {question}
"""
print(ask_llm(prompt))