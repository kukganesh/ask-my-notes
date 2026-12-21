from pathlib import Path
from chunks import chunk_note

def load_chunks(folder):
    all_chunks = []
    for path in sorted(Path(folder).glob("*.md")):
        with open(path, encoding="utf-8") as file :
            text = file.read()
            all_chunks.extend(chunk_note(path.name, text))
    return all_chunks