import requests
from sys import argv

res = requests.post(
    "http://localhost:11434/api/generate",
    json={
        "model": "llama3.1:8b",
        "prompt": "Say hello in one sentence.",
        "stream": False,
    },
    timeout=120,
)

print(res.status_code)
print(res.json()["response"])