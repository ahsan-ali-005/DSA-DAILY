# Day 89: Letter Combinations of a Phone Number (LeetCode 17)

## Code Understanding / Approach of code: (thinking when code)

- Store the digit → letters mapping in a dictionary.
- Each digit is one position in the answer, so pick one letter per digit.
- `backtrack(i, curStr)`: `i` is the current digit, `curStr` is the string built so far.
- Loop over the letters of `digits[i]`, add one, and recurse to `i + 1`.
- When `len(curStr) == len(digits)`, the combination is complete, so save it.

## Dry Run Takeaway

**Fix one letter, try every option for the next digit, then move to the next letter.**

`digits = "23"`

- Pick `a` → try `d`, `e`, `f` → `ad`, `ae`, `af`
- Pick `b` → try `d`, `e`, `f` → `bd`, `be`, `bf`
- Pick `c` → try `d`, `e`, `f` → `cd`, `ce`, `cf`

## Pattern

**Backtracking** (choose one option per position), same family as Subsets (LeetCode 78).

## Complexity

- **Time: O(n × 4ⁿ)**, at most 4 choices per digit, and each combination has length `n`.
- **Space: O(n)** for the recursion depth (output not counted).

## Things to remember

- `curStr + c` creates a new string, so there is no need to `pop()` after the recursive call.
- Loop over the letters of the current digit, not over `digits`.
- Check `if digits:` before starting, otherwise an empty input gives `[""]`.

## Edge Cases

- `"" → []`
- `"2" → ["a","b","c"]`
- `"79" → 16 combinations` (both digits have 4 letters)