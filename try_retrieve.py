from loader import load_chunks
from pathlib import Path
from retrieve import top_chunks, score
folder = Path(__file__).resolve().parent / "notes"
chunks = load_chunks(folder)
question = "What mistakes did I make with the JWT token?"
chunks = top_chunks(question, chunks)
for chunk in chunks :
    print(chunk["source"], score(question, chunk["text"]), chunk["text"][:50].replace("\n", " "))