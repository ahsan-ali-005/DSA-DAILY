# Day 90: Generate Parentheses (LeetCode 22)

## Code Understanding / Approach of code: (thinking when code)

- Build the string one bracket at a time, using a stack.
- I can add `(` only if `openN < n`.
- I can add `)` only if `closedN < openN`, so the string never becomes invalid.
- When `openN == closedN == n`, the string is complete, so save it.
- After each recursive call, pop the bracket to try the next choice.

## Dry Run Takeaway

**Insight:** Go deep with one choice, then undo it and try the other.

Example `n = 2`:

- `""` → `(` → `((` → `(()` → `(())` ✅ save
- Pop back to `(`
- `(` → `()` → `()(` → `()()` ✅ save
- Result: `["(())", "()()"]`

## Pattern

**Backtracking** (choose → explore → undo), same pattern as Subsets (LeetCode 78).

## Complexity

**Time:** `O(4^n / √n)`, because the number of valid strings grows as the Catalan number and each one takes `O(n)` to join.

**Space:** `O(n)` for the stack and recursion depth (excluding the output).

## Things to remember

- `closedN < openN` is the rule that keeps every string valid.
- Every `append` needs a matching `pop`.
- `"".join(stack)` saves a copy of the current string.

## Edge Cases

- `n = 1` → `["()"]`
- `n = 8` (maximum) → 1430 strings