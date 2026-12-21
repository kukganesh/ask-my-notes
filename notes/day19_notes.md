# Day 19 Notes - Thursday 17 Dec 2026

Week 3, day 5. I did four redos and three new problems. Then I finished JWT: each user only sees their own expenses, the React page has register, login and auto logout, and both projects are live with authentication.

## What I did

| Block | Done |
|---|---|
| LeetCode redo (cold) | #1456, #724, #303 |
| LeetCode redo (already solved by mistake) | #35 |
| LeetCode new | #203, #744, #682 |
| API | `user_id` on expenses, token carries the user id, every endpoint uses the owner, ownership checks, `requirements.txt`, `SECRET_KEY` set on Render |
| Frontend | Login form, token in state, token on every request, Register, token kept in `localStorage`, auto logout on 401, restyled page |
| Git | Merged `jwt-auth` and `jwt-login` into `main`, deleted the old branches, updated both READMEs and the screenshot |
| Tracker | Updated after each problem |

## New things I learned

- **The owner comes from the token, never from the request.** The token holds the user id (`sub`), and every query uses it. A user cannot ask for someone else's data by sending a different id.
- **A new column needs a new table.** `CREATE TABLE IF NOT EXISTS` skips a table that already exists, so for local test data I deleted `expenses.db` and let it rebuild.
- **`sub` must be a string.** The token stores `str(row["id"])`, and `get_current_user` turns it back with `int(...)`.
- **Order of checks:** "not found" first, then "not yours". Reading `x["user_id"]` when `x` is `None` crashes with a 500.
- **Status codes:** 401 means not logged in or a bad token, 403 means logged in but not allowed, 404 means not found, 409 means the username is already taken.
- **`raise` is not optional.** `HTTPException(...)` on its own creates the error and throws nothing.
- **Send the token:** `Authorization: Bearer <token>` in the headers of every request to a locked endpoint.
- **A locked API answers with an object.** Saving it as the expense list crashed React with "map is not a function". Check `res.ok` before saving.
- **`useEffect(() => { if (token) loadExpenses() }, [token])`.** State updates after the function ends, so calling `loadExpenses()` right after `setToken(...)` would use the old empty token. This does not loop, because `loadExpenses` changes `expenses`, not `token`.
- **`res.status`** tells apart a 409 (name taken) from a 422 (bad password). `res.ok` cannot.
- **`localStorage`** keeps the token across refreshes, but any script on the page can read it. httpOnly cookies are safer.
- **Auto logout:** on a 401 in `loadExpenses`, clear the token and the list, remove it from `localStorage`, and show a message.
- **Secrets:** `SECRET_KEY` is set only on Render, never committed. The default in the code is for local use.
- **Git branches:** deleting a branch on GitHub does not move my local folder off it. After a merge: `git checkout main`, `git pull`, `git branch -d <branch>`, `git fetch --prune`. Run `git branch` before every commit.
- **First greater (#744):** binary search with `letters[mid] <= target` moving left, else right. `left` ends on the first greater letter. `left % len(letters)` wraps to the start.
- **Prefix sum with an inclusive list (#303):** `prefix[right] - prefix[left] + nums[left]` works even when `left` is 0.
- **Remove nodes from a list (#203):** skip the node with `temp.next = temp.next.next`, and do not move `temp` after a skip, because the next node might match too.
- **Stack simulation (#682):** push scores, pop on `C`, and keep a running total.

## LeetCode today

| # | Problem | Idea |
|---|---|---|
| 1456 (redo 2) | Maximum Number of Vowels in a Substring | Count the first window, then slide: drop left, add right |
| 724 (redo 2) | Find Pivot Index | Prefix list, `right = total - prefix[i] - nums[i]` |
| 303 (redo 2) | Range Sum Query - Immutable | Inclusive prefix list, O(1) per query |
| 35 (redo 1) | Search Insert Position | Binary search, return `left` on a miss |
| 203 | Remove Linked List Elements | Skip head matches, then skip the next node |
| 744 | Find Smallest Letter Greater Than Target | Linear scan first, then binary search on `<=` |
| 682 | Baseball Game | Stack of scores and a running total |

I skipped #496 (Next Greater Element I), because I did not know the idea yet. It is the same idea as #739, so it comes after that redo.

## Mistakes today

| Mistake | Fix |
|---|---|
| `get_current_user`: wrote `HTTPException(...)` without `raise` | Add `raise`. Otherwise a bad token crashes with a 500 |
| `getById` and `update_expense`: checked the owner before checking that the row exists | Check "not found" first |
| React: `expenses.map is not a function` after locking the API | The API sent an error object. Check `res.ok` before `setExpenses` |
| #724: wrote script code with `exit(...)` and unused variables | Use the class, `return`, and delete what is unused |
| #203: used `try/except AttributeError` for an empty list | Check with `while head and head.val == val` |
| Pushed a README from the old branch after deleting it on GitHub | I was still on that branch locally. Check `git branch` first |

## Remarks

- Seven problems and the whole login flow in one day.
- Step by step worked for JWT. Every step had a test, so each bug showed up right away.
- I wrote the endpoint and React logic myself. The CSS was written with AI, and the README says so.
- #35 was already solved on 3 Dec. It was my tutor's mistake to give it, and it still counted as a redo.

## Still confusing / to revisit

- #560 and #739 (both needed help).
- Why the fast pointer must catch the slow one inside a cycle.
- Transactions in SQLite (`commit`, `rollback`).

## Open items

- Check that the commits show `kukganesh`: `git log -1 --format="%an %ae"`.
- pytest (small), then Docker.
- Regex lecture, still pending.
- PostgreSQL, so data survives restarts on Render.
- Week 1 README: swap #217 for #26, unless #217 was really done.
- Transfer `python-week1` to `kukganesh`. Ask the placement cell about summer internship drives.
- Weekly handwritten diary on Saturday.

## Redo schedule

- Fri 18 Dec: #560, #739
- Sat 19 Dec: #206
- Sun 20 Dec: #21
- Mon 21 Dec: #19
