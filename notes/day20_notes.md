# Day 20 Notes - Friday 18 Dec 2026

Week 3, day 6. A light day, with two cold redos and one new problem. The main thing I got from it is what a monotonic stack is.

## What I did

| Block | Done |
|---|---|
| LeetCode redo (cold) | #560, #739 |
| LeetCode new | #496 (brute force only) |
| Tracker | #560 set to Redone 2, #739 to Redone 1, #496 In progress |
| Git | Committed and pushed |

## New things I learned

- **#560, the three steps per number, in this order:** add the number to `total`, look up `total - k` and add its **count** to the answer, then record `total` in the dictionary. The dictionary starts as `{0: 1}`. Looking up first stops a subarray from matching itself.
- **The `+1` and `= 1` belong to the dictionary.** They record that a prefix sum was seen. The answer gets `d[lookUp]`, not 1.
- **Monotonic stack (#739):** keep a waiting list of days that have not found a warmer day, as **indexes**. For each day, while the list is not empty and today is warmer than the day at the end, pop it and set `ans[prev] = i - prev`. Then add today.
- **Why only the end of the list matters:** the waiting days are ordered from warm to cold, so the one at the end is the coldest. If today is not warmer than that, it is not warmer than any of the others.
- **Why it is O(n):** each day is added once and removed at most once, even though there is a `while` inside the `for`.
- **#496 brute force:** find the number's index in `nums2` with `.index`, scan to the right, take the first bigger number, otherwise `-1`.

## LeetCode today

| # | Problem | Idea |
|---|---|---|
| 560 (redo 2) | Subarray Sum Equals K | Prefix sums in a dictionary, lookup then record, `{0: 1}` to start |
| 739 (redo 1) | Daily Temperatures | Brute force alone, stack version from a skeleton with one blank |
| 496 | Next Greater Element I | Brute force with `.index` and a scan to the right |

## Mistakes today

| Mistake | Fix |
|---|---|
| #560: I remembered "prefix sum and a dictionary" but not the order of the three steps | Lookup first, then record. Add `d[lookUp]`, not 1 |
| #739: I could write the double loop but not the stack | Waiting list of indexes, pop while today is warmer |
| #496: my first stack attempt copied `nums2` for every number and did not decrease the counter when it popped a smaller number. It failed on `[1]` and `[3,1,0]` | Throw it away and write the plain version first, then the stack |

## Remarks

- A weak day for volume. I got busy in the evening and did only one new problem.
- Writing the plain version before the clever one worked better than patching a wrong clever one.

## Still confusing / to revisit

- The monotonic stack. I can follow it, but I cannot yet write it cold.
- #560. It still needs the order explained.

## Open items

- Finish #496 with the stack version.
- pytest, the Week 3 README and Docker.

## Redo schedule

- Sat 19 Dec: #206
- Sun 20 Dec: #21
- Mon 21 Dec: #19
- Tue 22 Dec: #739 (cold, no hint)
- Wed 23 Dec: #560 (cold)
