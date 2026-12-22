import re

STOP_WORDS = {"what", "with", "that", "this", "have", "from", "when", "does",
              "about", "which", "there", "were", "been", "did", "the", "and",
              "for", "how", "why", "you", "are", "was", "can"}

def day_in_question(question):
    match = re.search(r"day\s*(\d+)", question.lower())
    if match:
        return "day" + match.group(1)
    return None

def score(question, text):
    words = question.lower().split()
    text = text.lower()
    title = text.split("\n")[0]
    total = 0
    for word in words:
        word = word.strip("?.,!")
        if len(word) < 3 or word in STOP_WORDS :
            continue
        else :
            if word in text :
                total += 1
                if word in title :
                    total += 2

    return total

def top_chunks(question, chunks, k=3) :
    day = day_in_question(question)

    def total(chunk):
        s = score(question, chunk["text"])
        if day :
            if day in chunk["source"] :
                s += 10 
        return s
    
    ranked = sorted(
        chunks,
        key=total,
        reverse=True
    )
    return ranked[:k]
