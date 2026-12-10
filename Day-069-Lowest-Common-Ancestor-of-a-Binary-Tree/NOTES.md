# Day 69: Lowest Common Ancestor of a Binary Tree (LeetCode 236)

## Code Understanding / Approach of code: (thinking when code)

- Search the whole tree for `p` and `q` using recursion.
- If the node is `None`, `p` or `q`, return it right away.
- Ask the left and right subtrees what they found.
- If both sides found something, the current node is the LCA.
- If only one side found something, pass it up.
- If neither found anything, return `None`.

## Dry Run Takeaway

Each call reports upward what it found; the answer is where the two reports meet.

Tree `[3,5,1,6,2,0,8,null,null,7,4]`, `p = 5`, `q = 4`:

- Start at 3 and go left to 5.
- 5 is `p`, so return 5 without going deeper.
- Right subtree of 3 (node 1) finds nothing, so it returns `None`.
- At 3, only the left side has a result, so the answer is 5.

## Pattern

**Tree DFS (bottom-up, post-order)**, same pattern as Diameter of Binary Tree.

## Complexity

- **Time: O(n)**, each node is visited at most once.
- **Space: O(h)**, recursion stack, where `h` is the tree height (O(n) for a skewed tree).

## Things to remember

- Compare nodes with `is`, because we want the exact node.
- Returning early at `p` is safe: both nodes are guaranteed to exist, so if `q` is not elsewhere, it is below `p`.
- In a BST (LeetCode 235) values tell us which way to go; here we must search both sides.

## Edge Cases

- `root = [1,2], p = 1, q = 2` → `1`
- `p` is an ancestor of `q` → `p`
- `p` and `q` in different subtrees of the root → `root`