# Day 17 Notes - Tuesday 15 Dec 2026

Week 3, day 3. Back home. I redid #238, started linked lists with six new problems, added PATCH (edit) to the React frontend, deployed it on Vercel, fixed CORS so the live page can reach the live API, and styled the page.

## What I did

| Block | Done |
|---|---|
| LeetCode redo (cold) | #238 |
| LeetCode new | #206, #876, #905, #141, #21, #118 |
| Frontend | PATCH (Edit button and update), `VITE_API_URL` environment variable, restyled page, README |
| Deployment | Frontend on Vercel. CORS fixed in the API so the Vercel address is allowed. Render redeployed |
| Tracker | Updated after each problem |

## New things I learned

- **A linked list is a chain of nodes.** Each node has `val` and `next`. The head is the first node, and the last node's `next` is `None`. I can only move forward by following `.next`: `while node: node = node.next`.
- **Returning a node returns the whole list.** A node carries the rest of the chain in `.next`, so `return prev` gives back the head of everything. `return prev.val` would give one number.
- **Reverse a list (#206):** `prev = None`, `curr = head`. In the loop: save `nxt = curr.next`, flip `curr.next = prev`, move `prev = curr`, move `curr = nxt`. Return `prev`. Save first, or the rest of the chain is lost.
- **A wrong attribute name fails silently.** `curr.nxt = prev` created a new attribute and never changed `next`, so the output was just `[5]`.
- **Middle node (#876):** count the nodes, then move `count // 2` steps. It returns the second middle for even lengths.
- **Cycle detection (#141):** a set of visited nodes works (O(n) space). The rabbit and tortoise version needs O(1) space: `slow` moves 1, `fast` moves 2, and they meet if there is a cycle. Check `while fast and fast.next`, and compare after moving.
- **Dummy node (#21):** start with a fake node and a `tail` pointer, attach the smaller node each time, then attach the leftover list. Return `dummy.next`.
- **Two pointers from both ends (#905):** swap when the left one is odd and the right one is even.
- **#118 is already optimal.** The triangle has about n²/2 numbers and each one has to be produced. A 0 ms runtime on a tiny input says nothing.
- **PATCH from the browser:** my API reads `item` and `amount` from the URL (query parameters), not a JSON body. The URL is `base / path / id ? name=value & name=value`. Use `encodeURIComponent` on text. The `/docs` page shows what every endpoint takes.
- **`VITE_` environment variables** are readable in the page, so `import.meta.env.VITE_API_URL || "http://127.0.0.1:8000"` works locally and when deployed.
- **CORS has to match the origin exactly:** scheme and host, no `/` at the end. It must sit inside `app.add_middleware(...)`, not as a stray line at the top of `main.py`.
- **A push does not always mean a redeploy.** I checked the Render Events page, and a Manual Deploy is the fallback.

## LeetCode today

| # | Problem | Idea |
|---|---|---|
| 238 (redo) | Product of Array Except Self | Prefix list, suffix list built then reversed, multiply |
| 206 | Reverse Linked List | `prev` / `curr` / `nxt`: save, flip, move, move |
| 876 | Middle of the Linked List | Count, then walk `count // 2` steps |
| 905 | Sort Array By Parity | Two pointers from both ends, swap |
| 141 | Linked List Cycle | Set of seen nodes, then rabbit and tortoise |
| 21 | Merge Two Sorted Lists | Dummy node and `tail`, attach the smaller one |
| 118 | Pascal's Triangle | Build each row from the previous row |

## Mistakes today

| Mistake | Fix |
|---|---|
| #206: `curr.nxt = prev` (typo) | `curr.next = prev`. A short output means check the spelling of `.next` first |
| PATCH: used the delete-selection `id` in the URL | Use `editingId` |
| PATCH: sent a JSON body, but the API reads query parameters | Put `?item=...&amount=...` in the URL |
| PATCH: no `loadExpenses()` after success | The table did not refresh. Reload the list after every change |
| `setError(""),` with a comma | Use a semicolon |
| CORS origins pasted at the top of `main.py` | Put them in the `allow_origins` list inside `app.add_middleware(...)` |
| Tried to "Create" a new repo from Vercel's template screen | Use Import a different Git Repository |

## Remarks

- Six new problems on a new topic in one day. Tracing on paper first made linked lists click.
- Needed the idea explained before #206, then the rest were solved without hints.
- The CSS was written with AI (Claude). The README says so. The React logic is mine.

## Still confusing / to revisit

- Why the fast pointer must catch the slow one inside a cycle, until I can explain it without the picture.
- #560 (needed three hints on its redo).
- Transactions in SQLite (`commit`, `rollback`).
- JWT authentication and pytest, not started.

## Open items

- Screenshot for the frontend README.
- Regex lecture, still pending.
- Week 1 README: swap #217 for #26, unless #217 was really done.
- Pin the two project repos on GitHub later.

## Redo schedule

- Wed 16 Dec: #3, #567
- Thu 17 Dec: #1456, #724, #303
- Fri 18 Dec: #560
- Sat 19 Dec: #206
- Sun 20 Dec: #21

## Tomorrow (Wednesday 16 Dec)

- Redos #3 and #567, cold.
- 1 or 2 new problems.
- Start JWT authentication for the API (small steps).
- Commit and push.
