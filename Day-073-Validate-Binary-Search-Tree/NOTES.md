# Day 73: Validate Binary Search Tree (LeetCode 98)

## Code Understanding / Approach of code: (thinking when code)

- Every node must lie inside a range `(left, right)`, not just be correct against its parent.
- The root can be anything, so start with `(-inf, inf)`.
- If the node is `None`, return `True`.
- If `node.val` is not strictly inside the range, return `False`.
- Going left: the current value becomes the new upper limit.
- Going right: the current value becomes the new lower limit.
- Both subtrees must be valid, so join them with `and`.

## Dry Run Takeaway

A node can be correct against its parent but still break an ancestor's limit.

`root = [5,4,6,null,null,3,7]`

- `5` in range `(-inf, inf)` → valid
- `4` in range `(-inf, 5)` → valid
- `6` in range `(5, inf)` → valid
- `3` in range `(5, 6)` → **invalid**, because 3 is in the right subtree of 5

## Pattern

**Tree DFS (pass the valid range down)**: top-down recursion, where each call carries information from its ancestors.

## Complexity

- **Time: O(n)**, because each node is visited at most once.
- **Space: O(h)**, because of the recursion stack (h = height of the tree, O(n) in the worst case).

## Things to remember

- Checking only `left child < node < right child` is not enough.
- Duplicates are not allowed, so use strict `<` and `>`.
- Going left updates the upper limit, going right updates the lower limit.

## Edge Cases

- `[1]` → `true`
- `[2,2,2]` → `false`
- `[5,4,6,null,null,3,7]` → `false`
- `[2147483647]` → `true`