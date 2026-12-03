# Day 62: Same Tree (LeetCode 100)

## Code Understanding
**Approach of code: (thinking when code)**
- Two trees are the same only if every matching position has the same value and the same shape.
- Walk both trees together, always looking at the same position in `p` and `q`.
- Both nodes are empty (`not p and not q`) → this spot matches, return `True`.
- Only one is empty, or the values differ → return `False`.
- Otherwise the current nodes match, so the left subtrees and the right subtrees must both match: `isSameTree(left, left) and isSameTree(right, right)`.

## Dry Run Takeaway
The empty-node check must come first, because `p.val` crashes if `p` is `None`.

Example: `p = [1,2]`, `q = [1,null,2]`
- Compare 1 and 1 → values equal, go to the left children
- Left: `p.left = 2`, `q.left = None` → only one is empty → return `False`
- `and` stops here, so the right side is never checked

## Pattern
**Tree DFS (recursion, walk both trees together)**
Same pattern as Maximum Depth of Binary Tree and Invert Binary Tree, but this time the recursion moves through two trees at once.

## Complexity
- **Time:** O(n), each node pair is visited once, where n is the number of nodes in the smaller tree
- **Space:** O(h), recursion stack depth equals the tree height (O(n) worst case for a skewed tree)

## Things to remember
- Base case order: both empty → `True`, then one empty or values differ → `False`
- "Both empty" means `True`, because two empty trees are the same
- Compare left with left and right with right (not left with right, that would be Symmetric Tree)
- `and` makes it short-circuit: one `False` stops the whole check

## Edge Cases
- `p = [], q = []` → `True`
- `p = [], q = [1]` → `False`
- `p = [1,2], q = [1,null,2]` → `False` (same values, different shape)
- `p = [1,2,1], q = [1,1,2]` → `False` (same shape, different values)