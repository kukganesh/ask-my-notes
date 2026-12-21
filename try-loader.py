from loader import load_chunks
from pathlib import Path
folder = Path(__file__).resolve().parent / "notes"
chunks = load_chunks(folder)
print(len(chunks))
counts = {}
for chunk in chunks:
    counts[chunk["source"]] = counts.get(chunk["source"], 0) + 1
print(counts)