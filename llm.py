import requests
import sys

MODEL = "llama3.1:8b"
URL = "http://localhost:11434/api/generate"

def ask_llm(prompt):
    res = requests.post(
        URL,
        json={"model": MODEL, "prompt": prompt, "stream": False, "options": {"temperature": 0}},
        timeout=120,
    )
    res.raise_for_status()
    return res.json()["response"]


