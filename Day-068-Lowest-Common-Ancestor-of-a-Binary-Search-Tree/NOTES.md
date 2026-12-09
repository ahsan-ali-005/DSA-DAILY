# Day 68: Lowest Common Ancestor of a Binary Search Tree (LeetCode 235)

## Code Understanding
**Approach of code: (thinking when code)**
- Start at `cur = root`.
- In a BST, left is smaller and right is larger, so I can decide the direction by comparing values.
- If both `p` and `q` are greater than `cur.val`, both are in the right subtree, so move right.
- If both are smaller than `cur.val`, both are in the left subtree, so move left.
- Otherwise they split here (or one of them equals `cur`), so `cur` is the LCA. Return it.

## Dry Run Takeaway
The LCA is the first node where `p` and `q` stop going in the same direction.

Example: `p = 2`, `q = 4` in tree `[6,2,8,0,4,7,9,null,null,3,5]`
- `cur = 6`: both 2 and 4 are smaller, so go left.
- `cur = 2`: 2 is not smaller than 2, so the "both smaller" check fails. Go to `else`.
- Return 2, because a node can be its own ancestor.

## Pattern
**BST Navigation (use the ordering to discard half the tree)**
- Same idea as Binary Search, but on a tree.

## Complexity
- **Time:** O(h), where h is the height of the tree. O(log n) if balanced, O(n) if skewed.
- **Space:** O(1), because it is iterative with no recursion stack.

## Things to remember
- A node can be an ancestor of itself, so `p == cur` or `q == cur` must land in `else`.
- Don't use the general binary tree DFS here. The BST property makes it much simpler.
- Both conditions need `and` (both on the same side). If only one is on a side, they split.

## Edge Cases
- `p` is the ancestor of `q` → return `p`
- `p` and `q` on different sides of root → return `root`
- `root = [2,1]`, `p = 2`, `q = 1` → `2`
- Skewed tree (only left or only right children) → still works, O(n)