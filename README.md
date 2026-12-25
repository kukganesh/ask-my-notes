# Ask My Notes

Ask questions about my own daily notes and get an answer written from the notes, with the source files listed. It is a small retrieval-augmented generation (RAG) app: it finds the note sections that match the question, gives only those to a local language model (Llama 3.1 8B or qwen3.5:4b through Ollama), and returns the answer. No API key and no cloud service.

**Status:** works locally from the command line and as a FastAPI endpoint. Docker, tests and a hosted demo are next (see the roadmap).

## How it works

```
notes/*.md
   -> split each note into sections (one chunk per "## " heading); every chunk keeps its source file
   -> score every chunk against the question (keyword match)
   -> keep the best 5 chunks
   -> build a prompt: "answer using only these notes", the 5 chunks, the question
   -> local model (Ollama) writes the answer
   -> answer + the list of source files
```

Retrieval details:
- Words in the question are matched against each chunk. Short words and common words ("what", "with", "that") are ignored, and punctuation is stripped.
- A word that matches the section title counts more than a word in the body.
- If the question names a day ("what did I learn on day 21?"), chunks from that day's file get a large bonus, so the right note is found even when other days have similar sections.
- The model runs at temperature 0, so the same question gives the same answer.

## Files

| File | What it does |
|---|---|
| `llm.py` | `ask_llm(prompt)`: sends the prompt to Ollama on `localhost:11434` and returns the text |
| `chunks.py` | `chunk_note`: splits one note into section chunks, each with its source file |
| `loader.py` | `load_chunks(folder)`: reads every `.md` file in a folder and chunks it |
| `retrieve.py` | `score`, `day_in_question`, `top_chunks`: keyword scoring and the day bonus |
| `rag.py` | `answer_question(question, expectation="")`: the whole pipeline in one function |
| `api.py` | FastAPI app with `POST /ask` |
| `ask.py` | command-line version |
| `manual_rag.py`, `hello_llm.py` | my first experiments: one note in the prompt, and the first model call |
| `notes/` | my daily notes, used as the sample data |

## Run it

You need Python 3, [Ollama](https://ollama.com) and the model:

```
ollama pull llama3.1:8b or qwen3.5:4b (if u want to use llama 3.1 8B you have to change the model in llm.py)
```

Set up and install (Windows PowerShell):

```
py -m venv .venv
.venv\Scripts\activate
pip install requests fastapi uvicorn
```

Command line:

```
py ask.py
```

It asks for a question and for what the answer should include (for example "a detailed answer, neatly formatted"; it can be left empty).

API:

```
py -m uvicorn api:app --reload
```

Open `http://127.0.0.1:8000/docs`, open `POST /ask` and send:

```json
{"question": "What mistakes did I make on day 23?", "expectation": ""}
```

Example response (shortened):

```json
{
  "answer": "- #112: used None as the end of a path (should be a leaf)\n- #101: could not see where to start (needed a helper function)\n- Loader: used append(list) instead of extend(list)",
  "sources": ["day23_notes.md"]
}
```

`expectation` is optional. Ollama must be running, and the first answer can take a few seconds.

## What I learned

- **RAG in one line:** find the notes that match the question, put only those in the prompt, and tell the model to answer from them. The model does not search anything itself.
- **Chunks must remember where they came from.** Every chunk is a dictionary with its text and its source file. Without that, 20 notes give 20 sections called "Mistakes today" and no way to tell them apart, and the answer cannot cite its source.
- **When an answer is wrong, look at what was retrieved first.** If the right chunk is missing, it is a retrieval problem. If it is there and the answer is still wrong, it is a model problem. They have different fixes.
- **The number of chunks is a trade-off.** With 3 chunks the answer was sometimes missing, because every day has the same section names and they tie. With 5 it was found. More chunks add noise and slow the model down.
- **Ties go to the first file.** A question about day 23 found only days 17 to 21, because equal scores keep the file order. That is why the day bonus exists.
- **Temperature 0** makes the model give the same answer every time. Without it, the same question gave "I don't know" once and a real answer the next time.
- **Telling the model what kind of answer I want** (the `expectation` field) changes the result. A request for a detailed answer found a mistake that the plain question missed.

## Limits

- **Keywords, not meaning.** A question about "authentication" will not find a section that only says "login" or "token". Embeddings would fix this.
- **A small local model.** It sometimes mixes up similar chunks from different days, and sometimes adds a "I don't know" after it has already answered.
- The day bonus only understands phrases like "day 23".
- Notes are read from disk on every request. That is fine for dozens of notes, not for thousands.
- No login: it answers from one shared notes folder.

## Roadmap

- [x] Call a local model from Python
- [x] Chunk notes by section and keep the source file
- [x] Keyword retrieval with a title bonus and a day bonus
- [x] `POST /ask` endpoint
- [x] API polish: lowercase keys, sources as a list, input validation
- [x] Tests
- [ ] Dockerfile
- [ ] Per-user notes: register and login (JWT), notes and chunks stored in PostgreSQL, `/ask` only searches the logged-in user's notes
- [ ] Hosted demo with a free hosted model (the app picks the model provider from an environment variable)
- [ ] Embeddings for retrieval by meaning