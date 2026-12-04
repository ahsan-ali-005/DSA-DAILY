# Day 63: Path Sum (LeetCode 112)

## Code Understanding

Approach of code: (thinking when code)

- A path must go from the root to a leaf, so I walk down the tree and carry a running sum (`curSum`).
- At every node, add its value: `curSum += root.val`.
- Base case 1: `if not root` → `False` (empty tree / went past a leaf).
- Base case 2: node is a leaf (`not root.left and not root.right`) → only here compare `curSum == targetSum`.
- Otherwise ask both children: `dfs(root.left, curSum) or dfs(root.right, curSum)`. One valid path is enough, so `or`.

## Dry Run Takeaway

The sum is checked only at a leaf, never in the middle of the tree.

Example: `root = [1,2,3]`, `targetSum = 5`

- dfs(1, 0) → curSum = 1, not a leaf, go left
- dfs(2, 1) → curSum = 3, leaf → 3 == 5? `False`
- back at 1, go right: dfs(3, 1) → curSum = 4, leaf → 4 == 5? `False`
- `False or False` → `False`

## Pattern

**Tree DFS (root-to-leaf path, carry the sum down)** — same pattern as Maximum Depth of Binary Tree, Invert Binary Tree and Same Tree (recursion on left and right), but here the value travels top-down as a parameter.

## Complexity

- **Time: O(n)** — every node is visited at most once.
- **Space: O(h)** — recursion stack depth equals the tree height (O(n) worst case for a skewed tree, O(log n) for a balanced one).

## Things to remember

- A leaf means no left AND no right child. A node with one child is not a leaf, so its sum must not be compared.
- Don't compare `curSum == targetSum` before the leaf check, or a partial path would wrongly count.
- `return False` for `None` nodes so a missing child never makes the `or` true.

## Edge Cases

- `root = [], targetSum = 0` → `False` (no paths in an empty tree)
- `root = [1], targetSum = 1` → `True` (the root is also a leaf)
- `root = [1,2], targetSum = 1` → `False` (1 is not a leaf, the only leaf is 2, sum 3)
- Negative values, e.g. `root = [-2,null,-3], targetSum = -5` → `True`