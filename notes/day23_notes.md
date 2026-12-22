# Day 23 Notes - Monday 21 Dec 2026

Week 4, day 2. Redo, three tree problems, and the first working version of "Ask my notes" (RAG over my own daily notes).

## What I did

| Block | Done |
|---|---|
| LeetCode redo (cold) | #19 (counting version) |
| LeetCode new | #100, #112, #101 |
| Ask my notes: setup | New repo, venv, Ollama fixed, `ask_llm` |
| Ask my notes: RAG | Manual RAG, chunking, loader, retrieval, answers from the top 5 chunks |
| Diary | Not done, moved to tomorrow |
| Resume outline | Not started |

## New things I learned

- **RAG in one line.** Find the notes that match the question, put only those in the prompt, and tell the model to answer from them. The model does not search anything itself.
- **Why not put everything in the prompt.** The context window is limited, every answer gets slower, and the useful lines get buried. So the notes are cut into chunks and only the best few go in.
- **Chunking.** One chunk per `## ` section: `text.split("\n## ")`, then `.strip()` and drop the empty pieces.
- **Chunks must remember where they came from.** Each chunk is a dictionary, `{"source": file_name, "text": section}`. Without `source`, 20 notes would give 20 chunks called "Mistakes today" and no way to tell them apart. The source is also what lets the app show where an answer came from.
- **`append` vs `extend`.** `append(list)` puts the whole list in as one item. `extend(list)` adds its items one by one. Using `append` gave a list of lists and the error `list indices must be integers or slices, not str`.
- **Keyword retrieval.** Score each chunk by how many question words appear in it, then sort and take the top `k`. `sorted(..., key=lambda chunk: score(...), reverse=True)[:k]`.
- **What made the scoring better.** Strip punctuation (`token?` never matched `token`), skip stop words like "what" and "with", keep short useful words like `jwt`, and give a bonus when a word is in the section title.
- **`k` is a trade-off.** With 3 chunks the "redo schedule" answer was missing, because every day has its own Redo schedule section and they tie. With 5 it was found. More chunks means more noise and a slower answer.
- **Temperature 0.** `"options": {"temperature": 0}` in the Ollama call makes the same prompt give the same answer every time. Without it the same question gave "I don't know" and a real answer.
- **Debugging a RAG app.** When an answer is wrong, first print what was retrieved. If the right chunk is missing, it's a retrieval problem. If it's there and the answer is still wrong, it's a model problem.
- **Telling the model what I want.** My own idea: an `expectation` input in the prompt. With "a detailed info on the mistakes I made" the model found the real bug (the missing `raise`). A clear target gives a better answer.
- **Limits of a small local model.** It can mix up overlapping chunks (five days of redo schedules) and then guess. A bigger model or embeddings fix this later.

## LeetCode today

| # | Problem | Idea |
|---|---|---|
| 19 | Remove Nth Node From End | Count the nodes, then remove node `length - n` (dummy node). One-pass two-pointer version is optional |
| 100 | Same Tree | Recursion on two nodes: both None is True, one None is False, values differ is False, then left and right must both match |
| 112 | Path Sum | Subtract the node value on the way down, and check `targetSum == root.val` only at a leaf |
| 101 | Symmetric Tree | Helper `mirror(a, b)` that compares `a.left` with `b.right` and `a.right` with `b.left` |

## Mistakes today

| Mistake | Fix |
|---|---|
| #112: used `None` as the end of a path | A path ends at a **leaf** (no left and no right child), not at `None` |
| #112: compared the leaf against 0 | Compare `targetSum == root.val` at the leaf, after passing down `targetSum - root.val` |
| #101: could not see where to start | Write a helper that takes two nodes, then compare the mirrored children |
| `manual_rag.py`: used `csv.DictReader` on a markdown note | Read plain text with `file.read()` |
| `ask_llm("prompt")` with quotes | Pass the variable `prompt`, not the string `"prompt"` |
| Ollama: `500 ... llama-server binary not found` | Reinstalled Ollama, then pulled `llama3.1:8b` again (models were wiped) |
| `all_chunks.append(list)` in the loader | Use `all_chunks.extend(list)` |
| Vague question to the model | Ask specific questions, and name the day when it matters |

## Remarks

- Four DSA solves today (one redo, three new), and a RAG app that answers from my own notes.
- Tree problems are getting easier: base case, calls on the children, combine. #101 still needed the helper idea.
- Building the app in tiny steps worked. Every step had one test, and every bug showed up right away.

## Still confusing / to revisit

- #101: coming up with the two-node helper by myself.
- #112: leaf check versus `None`.
- Why the model sometimes says "I don't know" when the chunk is there. I need to print the retrieved chunks and look.

## Open items

- Step 6 tomorrow: move the logic into `rag.py` as `answer_question(question, expectation="")` that returns `{"answer", "sources"}`, then FastAPI `/ask`.
- Delete the unused `import sys` from `llm.py`.
- Docker: commit the Dockerfile and `.dockerignore`, add "Run it with Docker" and "Run the tests" to the API README, and tick `- [x] Dockerfile`.
- Write the diary for Week 2 and Week 3 (moved to tomorrow).
- Resume: one-page outline.
- Check that commits show `kukganesh`: `git log -1 --format="%an %ae"`.

## Redo schedule

- Tue 22 Dec: #739 (cold, no hint)
- Wed 23 Dec: #560 (cold)
- Thu 24 Dec: #496 (cold)
- Fri 25 Dec: #852
- Sat 26 Dec: #104
- Sun 27 Dec: #112
- Mon 28 Dec: #101
