# Day 65: Subtree of Another Tree (LeetCode 572)

## Code Understanding
Approach of code: (thinking when code)
- Two jobs, so two functions: `sameTree` checks "are these two trees identical?", `isSubtree` decides where to check.
- `sameTree(s, t)` walks both trees together:
  - both null → `True`
  - both exist and values match → left must match AND right must match
  - anything else → `False`
- `isSubtree(root, subRoot)` tries every node of `root` as a starting point:
  - `subRoot` is empty → `True` (an empty tree is a subtree of anything)
  - `root` is empty → `False` (nothing left to try)
  - `sameTree(root, subRoot)` is true → `True`
  - otherwise try `root.left` OR `root.right`

## Dry Run Takeaway
`sameTree` only checks one starting point. `isSubtree` moves that starting point down the tree.

root = [3,4,5,1,2], subRoot = [4,1,2]
- At node 3: `sameTree(3, 4)` → values differ → `False`
- Go left, node 4: `sameTree(4, 4)` → match
- `sameTree(1, 1)` → `True`, `sameTree(2, 2)` → `True`
- Result → `True`

## Pattern
**Tree DFS (recursion inside recursion)**
Same helper as Same Tree (LeetCode 100): reuse it, then try it at every node.

## Complexity
- **Time: O(m × n)** — `m` nodes in `root`, `n` nodes in `subRoot`. In the worst case, `sameTree` runs up to `n` steps at each of the `m` nodes.
- **Space: O(h)** — recursion stack depth, where `h` is the height of `root` (O(m) if the tree is skewed).

## Things to remember
- Order of base cases matters: check `not subRoot` first, then `not root`.
- A subtree must match all the way down to the leaves, not just the top node. Same value at the top is not enough (Example 2 fails because of the extra `0` node).
- Reuse small solved problems as helpers (Same Tree here).

## Edge Cases
- `root = [1,1]`, `subRoot = [1]` → `False` (the extra child under the first 1 breaks the match, the second 1 matches)
- `subRoot` identical to `root` → `True` (a tree is a subtree of itself)
- `subRoot` bigger than `root` → `False`
- Same values but different structure → `False`