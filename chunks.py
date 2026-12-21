def chunk_note(source, text):
    parts = text.split("\n## ")
    chunks = []
    for part in parts:
        part = part.strip()
        if part :
            chunks.append({"source" : source, "text" : part})
    return chunks
