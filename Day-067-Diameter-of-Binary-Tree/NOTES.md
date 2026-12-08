# Day 67: Diameter of Binary Tree (LeetCode 543)

## Code Understanding
**Approach of code: (thinking when code)**
- Diameter = longest path between any two nodes, counted in edges
- The longest path bends at some node: its left height + its right height
- So at every node, I calculate `left + right` and keep the maximum in `self.res`
- But each node must give its parent only its own height: `1 + max(left, right)`
- `dfs` returns 0 for a `None` node (base case)
- Call `dfs(root)` once, then return `self.res`

## Dry Run Takeaway
The answer is not returned by `dfs`. `dfs` returns the height, and the answer is collected on the side in `self.res`.

Tree `[1,2,3,4,5]`:
- dfs(4): left = 0, right = 0, res = 0, returns 1
- dfs(5): left = 0, right = 0, res = 0, returns 1
- dfs(2): left = 1, right = 1, res = 2, returns 2
- dfs(3): left = 0, right = 0, res = 2, returns 1
- dfs(1): left = 2, right = 1, res = 3, returns 3
- Final answer: 3

## Pattern
**Tree DFS (bottom-up)**: same pattern as Maximum Depth of Binary Tree and Balanced Binary Tree.
Children return their height, the parent uses both heights to update a global answer.

## Complexity
- **Time: O(n)**, every node is visited exactly once
- **Space: O(h)**, recursion stack, where h is the tree height (O(n) worst case for a skewed tree)

## Things to remember
- The diameter is counted in edges, not nodes, so `left + right` needs no +1
- The longest path may not pass through the root, so update `self.res` at every node, not only at the root
- `dfs` returns height (`1 + max(left, right)`), not the diameter
- Without `self.res`, the best value found in a lower node would be lost

## Edge Cases
- `[1]` → `0`
- `[1,2]` → `1`
- `[1,2,3,4,5]` → `3`
- Skewed tree `[1,2,null,3]` → `2`