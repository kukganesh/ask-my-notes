from pathlib import Path
from chunks import chunk_note
path = Path(__file__).resolve().parent / "notes" / "day19_notes.md"
with open(path,encoding="utf-8") as file :
    text = file.read()
    chunks = chunk_note(text)

for chunk in chunks:
    print(len(chunk), chunk[:60].replace("\n", " "))