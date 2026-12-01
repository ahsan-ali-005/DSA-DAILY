# Day 60: Maximum Depth of Binary Tree (LeetCode 104)

## Code Understanding
**Approach of code: (thinking when code)**
- Ask: "If I already knew the depth of the left and right subtrees, what is this node's depth?"
- A null node has depth 0, which is the base case that stops the recursion.
- Otherwise, take the deeper of the two children and add 1 for the current node.
- Recursion goes down to the leaves first, then the answers come back up to the root (bottom-up).

## Dry Run Takeaway
Depth of a node = 1 + max(left depth, right depth). Nothing is computed on the way down; the work happens on the way back up.

Tree: `3 → (9, 20 → (15, 7))`
- Node 9: both children null → 1 + max(0, 0) = 1
- Node 15: leaf → 1
- Node 7: leaf → 1
- Node 20: 1 + max(1, 1) = 2
- Node 3: 1 + max(1, 2) = 3

## Pattern
**Tree DFS (recursion, bottom-up)**
- Solve the children first, then use their answers to solve the current node.

## Complexity
- **Time: O(n)**, because every node is visited exactly once.
- **Space: O(h)**, for the recursion stack, where h is the tree height (O(log n) if balanced, O(n) if skewed).

## Things to remember
- The `1 +` counts the current node; forgetting it returns 0 for every tree.
- The base case is `if not root: return 0`, so an empty tree gives 0 and a leaf gives 1.
- The same shape (base case, recurse left and right, combine) appears in many tree problems.

## Edge Cases
- `[]` → 0
- `[1]` → 1
- `[1,null,2]` → 2
- Skewed tree (only left or only right children) → depth equals the number of nodes