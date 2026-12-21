# Day 18 Notes - Wednesday 16 Dec 2026

Week 3, day 4. I did two redos and four new problems, then built most of JWT authentication for the expense API: register, login, token check, and locking the expense endpoints. Everything is on the `jwt-auth` branch.

## What I did

| Block | Done |
|---|---|
| LeetCode redo (cold) | #3 (third time), #567 |
| LeetCode new | #19, #1047, #739, #234 |
| API | `users` table, `/register`, `/login`, JWT token, `/me`, expense endpoints locked with a token |
| Git | Committed and pushed on a new branch `jwt-auth` (not merged into `main`) |
| Tracker | Updated after each problem |

## New things I learned

- **Hash, not encrypt.** A password is stored as a bcrypt hash. A hash cannot be turned back into the password. To log in, `bcrypt.checkpw(typed.encode(), saved_hash.encode())` hashes the typed password with the salt stored inside the saved hash and compares.
- **`gensalt()`** adds random salt, so the same password gives a different hash every time.
- **Never return the hash from the API.** `/register` returns only `id` and `username`.
- **Same 401 message for both failures.** "Wrong username or password" for an unknown user and for a wrong password, so an attacker cannot find out which usernames exist.
- **`conn.commit()` is needed after every INSERT.** Without it the row looked saved, but ids stayed at 1 and nothing was kept.
- **`sqlite3.IntegrityError`** from the UNIQUE username is caught and turned into a 409 "Username already taken".
- **A JWT is signed, not hidden.** Anyone can read the payload on jwt.io. Never put a password in it. The signature only proves that nobody changed it.
- **Payload:** `sub` is who the token belongs to, `exp` is when it dies (30 minutes). `jwt.encode(payload, SECRET_KEY, algorithm="HS256")` creates it.
- **`SECRET_KEY`** comes from an environment variable and is never committed. The fallback `"dev-only-change-me"` is for local use only. On Render I must set a real random value.
- **`HTTPBearer()` and `Depends`.** `Depends(bearer)` pulls the token out of the `Authorization: Bearer ...` header. `Depends(get_current_user)` runs my check function before the endpoint. If it raises a 401, the endpoint never runs.
- **`jwt.decode(token, SECRET_KEY, algorithms=["HS256"])`** checks the signature and the expiry. Fake, edited or expired tokens raise `jwt.PyJWTError`, which I turn into a 401.
- **`/register` and `/login` stay open.** Nobody has a token before logging in.
- **Branch workflow:** `git checkout -b jwt-auth`, commit, `git push -u origin jwt-auth`. `main` keeps deploying the old working version.
- **Dummy node again (#19):** removing the head crashes without it. With a dummy in front, every removal is the same operation. Return `dummy.next`.
- **#567 with a dictionary compare** of letter counts per window was faster than my first letter-id sum, which collided.
- **Monotonic stack (#739):** keep a stack of indices with falling temperatures. When a warmer day arrives, pop the colder days and set `answer[i] = today - i`. Each index is pushed and popped once, so O(n).
- **Palindrome list in O(1) space (#234):** find the middle with rabbit and tortoise, reverse the second half, compare from both heads. It changes the list (real code would reverse the half back).

## LeetCode today

| # | Problem | Idea |
|---|---|---|
| 3 (redo 3) | Longest Substring Without Repeating | Variable window with a set or dict |
| 567 (redo) | Permutation in String | Fixed window, compare letter counts |
| 19 | Remove Nth Node From End | Dummy node, two pointers n apart |
| 1047 | Remove All Adjacent Duplicates | Stack: pop if the top equals the new letter |
| 739 | Daily Temperatures | Brute force mine, monotonic stack from the solution |
| 234 | Palindrome Linked List | Middle, reverse second half, compare |

## Mistakes today

| Mistake | Fix |
|---|---|
| #19: crashed when the head had to be removed | Add a dummy node before the head |
| #1047: first recursive version was slow | Use a stack |
| #739: could not see the stack idea alone | Looked at the solution and traced it. Redo it on Fri 18 Dec |
| `/register`: no `conn.commit()`, ids stayed at 1 | Commit after the INSERT |
| `/login` route written as `/users/{username}` | Use `@app.post("/login")`. A path parameter needs a matching function parameter |
| Step 2 of JWT was too big in one message | Went back to one tiny step at a time. That works for me |

## Remarks

- Six problems plus a lot of JWT in one evening.
- #234 solved cold in O(1) space, using two things I learned this week.
- #739 needed the solution, so it is a real redo, not a formality.
- I wrote the endpoint logic myself, and used help only for explaining the concepts.

## Still confusing / to revisit

- Why the fast pointer must catch the slow one inside a cycle.
- #560 (needed three hints on its redo) and #739.
- Transactions in SQLite (`commit`, `rollback`).
- What happens to old tokens if the SECRET_KEY changes (they all stop working).

## Open items

- JWT 5a: add `user_id` to expenses, then 5b (save the owner on insert), 5c (filter every query by the owner).
- Add `pyjwt` and `bcrypt` to `requirements.txt`, set `SECRET_KEY` on Render, then merge `jwt-auth` into `main` only once the frontend has a login screen.
- Frontend login screen in React.
- Then pytest (small) and Docker.
- Screenshot for the frontend README, regex lecture, Week 1 README fix (#217 to #26).

## Redo schedule

- Thu 17 Dec: #1456, #724, #303
- Fri 18 Dec: #560, #739
- Sat 19 Dec: #206
- Sun 20 Dec: #21
- Mon 21 Dec: #19
