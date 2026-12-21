def chunk_note(text):
    parts = text.split("\n## ")
    chunks = []
    for part in parts:
        part = part.strip()
        if part :
            chunks.append(part)
    return chunks
