# Day 87: Subsets II (LeetCode 90)

## Code Understanding / Approach of code: (thinking when code)

- Sort `nums` first, so equal values sit next to each other.
- At each index there are two choices: take the number or skip it.
- Take: append `nums[i]`, recurse on `i+1`, then pop.
- Skip: jump past all copies of `nums[i]`, then recurse on `i+1`.
- When `i == len(nums)`, save a copy of `subset`.

## Dry Run Takeaway

Once you skip a value, skip **all** its copies, or you build the same subset twice.

`nums = [1,2,2]`

- Take 1 → take 2 → take 2 → `[1,2,2]`
- Take 1 → take 2 → skip 2 → `[1,2]`
- Take 1 → skip both 2s → `[1]`
- Skip 1 → take 2 → take 2 → `[2,2]`
- Skip 1 → take 2 → skip 2 → `[2]`
- Skip 1 → skip both 2s → `[]`

## Pattern

**Backtracking (include / exclude) + Skip Duplicates**, same pattern as Subsets, with one extra skip step.

## Complexity

- **Time: O(n·2ⁿ)**, up to 2ⁿ subsets and each copy takes up to O(n).
- **Space: O(n)** for the recursion stack and `subset` (output not counted).

## Things to remember

- Sort before backtracking, otherwise the duplicate check fails.
- The skip loop goes **after** `pop()`, only for the exclude branch.
- Append `subset[::]` (a copy), not `subset` itself.

## Edge Cases

- `[0]` → `[[],[0]]`
- `[2,2,2]` → `[[],[2],[2,2],[2,2,2]]`
- `[1,2,3]` → all 8 subsets (no duplicates to skip)