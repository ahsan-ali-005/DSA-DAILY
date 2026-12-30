# Day 88: Permutations (LeetCode 46)

## Code Understanding / Approach of code: (thinking when code)

- Solve a smaller problem first: get all permutations of `nums[1:]`.
- Take the left-out number `nums[0]`.
- Insert it at every position of each smaller permutation (`0` to `len(p)`).
- Copy `p` before inserting, so the original stays unchanged.
- Base case: an empty list returns `[[]]`.

## Dry Run Takeaway

One-line insight: every new number can go into every gap of the old permutations.

`nums = [1,2,3]`

- Base case `[]` → `[[]]`
- Add `3` → `[[3]]`
- Add `2` → `[[2,3], [3,2]]`
- Add `1` to `[2,3]` → `[1,2,3]`, `[2,1,3]`, `[2,3,1]`
- Add `1` to `[3,2]` → `[1,3,2]`, `[3,1,2]`, `[3,2,1]`

## Pattern

**Recursion (insert at every position)**, part of the Backtracking topic.

## Complexity

- **Time: O(n · n!)**, because there are `n!` permutations and building each one takes up to `n` steps.
- **Space: O(n · n!)**, because the result stores `n!` lists of length `n`. Recursion depth is `n`.

## Things to remember

- Base case is `[[]]`, not `[]`. With `[]`, the loop over `perms` never runs and the answer stays empty.
- Use `range(len(p)+1)`, so the number can also go at the end.
- Always `p.copy()` before `insert`.

## Edge Cases

- `[1]` → `[[1]]`
- `[0,1]` → `[[0,1], [1,0]]`
- `[-1,0,1]` → 6 permutations (negative numbers work the same way)