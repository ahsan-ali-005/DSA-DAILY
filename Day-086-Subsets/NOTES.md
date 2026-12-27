# Day 86: Subsets (LeetCode 78)

## Code Understanding / Approach of code: (thinking when code)

- Every number has only two choices: **take it** or **skip it**.
- `dfs(i)` decides for the number at index `i`.
- Take: append `nums[i]`, then call `dfs(i + 1)`.
- Skip: pop it, then call `dfs(i + 1)` again.
- When `i >= len(nums)`, all choices are made, so save a copy of `subset`.

## Dry Run Takeaway

Each path from start to end of the choices gives one subset.

`nums = [1,2]`

- Take 1, take 2 → save `[1,2]`
- Pop 2, skip 2 → save `[1]`
- Pop 1, skip 1, take 2 → save `[2]`
- Pop 2, skip 2 → save `[]`

## Pattern

**Backtracking (Include / Exclude)**

## Complexity

- **Time: O(n · 2ⁿ)** because there are 2ⁿ subsets and copying each takes up to O(n).
- **Space: O(n)** for the recursion stack and `subset` (output not counted).

## Things to remember

- Use `res.append(subset.copy())`. Without `.copy()`, every saved entry points to the same list, which ends up empty.
- `pop()` undoes the choice before trying the other one.
- Both calls use `i + 1`.

## Edge Cases

- `[0]` → `[[],[0]]`
- `[-1,1]` → `[[-1,1],[-1],[1],[]]`