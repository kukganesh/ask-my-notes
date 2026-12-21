# Day 21 Notes - Saturday 19 Dec 2026

Week 3, day 7. I redid #206, did three new problems including the stack version of #496, wrote six pytest tests for the API, and started installing Docker.

## What I did

| Block | Done |
|---|---|
| LeetCode redo (cold) | #206 |
| LeetCode new | #496 (stack version), #852, #83 |
| API | pytest: a throwaway database, a helper that registers and logs in, six tests |
| Git | Pushed the tests and the updated README |
| Docs | Week 3 README |
| Docker | Install started, basics tomorrow |
| Tracker | Updated after each problem |

## New things I learned

- **A monotonic stack** keeps its items in one fixed order and pops anything that would break it. The problems that need it say "for each element, find the next greater or smaller one". The loop is: while the stack is not empty and the new item beats the end, pop and record the answer, then push.
- **Three small changes between those problems:** store numbers or indexes, use `>` or `<`, and record the new number or the distance.
- **#496 with a dictionary:** run the stack over `nums2`, store `nxt[popped] = n`, and answer each number of `nums1` with `nxt.get(x, -1)`.
- **Binary search does not need a sorted array.** It needs a yes-or-no question whose answer changes only once. For #852 the question is `arr[mid] < arr[mid + 1]`: yes means the peak is on the right, no means `mid` or something to its left.
- **`while left < right` with `right = mid`** is the version where `mid` can still be the answer. It ends with both pointers on the answer.
- **#83 is the same rule as #203:** after skipping a node, do not move forward.
- **pytest:** a test is a function whose name starts with `test_`. `TestClient(app)` calls the API in memory. `assert` is what must be true.
- **`conftest.py`** is loaded before the tests. I set an environment variable in it, before `main` is imported, so the app uses a temporary database and never touches `expenses.db`.
- **`DB_PATH` from an environment variable,** with the old path as the default. The live site does not change.
- **A helper (`auth_headers`)** registers and logs in a user and returns the token header, so each test makes its own users and does not depend on another test.
- **`requirements-dev.txt`** holds pytest, so Render does not install test tools.
- **A test for the rule that matters:** Bob cannot read or delete Alice's expense, and his own list is empty.

## LeetCode today

| # | Problem | Idea |
|---|---|---|
| 206 (redo 1) | Reverse Linked List | prev / curr / nxt, then `return prev` |
| 496 | Next Greater Element I | Monotonic stack over `nums2`, dictionary of next greater |
| 852 | Peak Index in a Mountain Array | Binary search on `arr[mid] < arr[mid + 1]` |
| 83 | Remove Duplicates from Sorted List | Skip the next node while it is equal, otherwise move on |

## Mistakes today

| Mistake | Fix |
|---|---|
| #206: the loop was right but I forgot `return prev` | After writing a function, ask what it gives back |
| #852: left `a = max(arr)` in the code. It was never used and made it O(n) | Delete unused lines, and check the complexity of every line |

## Remarks

- Six tests, all passing, and it took under an hour in small steps. I do not enjoy testing, but the ownership test is worth having.
- The monotonic stack made more sense once I wrote the plain version first and then the stack one.
- Week 3 total: 19 new problems and 14 redos.

## Still confusing / to revisit

- Writing the monotonic stack cold. #739 on Tue and #496 on Thu will show.
- #560 order of the three steps.

## Open items

- Docker basics: a Dockerfile, build, run, then commit it.
- The handwritten diary for Week 3, due tonight.
- Check that commits show `kukganesh`.
- Week 4: the AI project (RAG with the Anthropic API), the resume and the GitHub cleanup.
- Regex lecture, PostgreSQL, the `python-week1` transfer, and the placement cell question.

## Redo schedule

- Sun 20 Dec: #21
- Mon 21 Dec: #19
- Tue 22 Dec: #739 (cold, no hint)
- Wed 23 Dec: #560 (cold)
- Thu 24 Dec: #496 (cold)
- Fri 25 Dec: #852
