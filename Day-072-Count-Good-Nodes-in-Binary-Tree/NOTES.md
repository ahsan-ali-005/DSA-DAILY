# Day 72: Count Good Nodes in Binary Tree (LeetCode 1448)

## Code Understanding / Approach of code: (thinking when code)
- A node is good if its value is greater than or equal to the biggest value on the path from the root to it.
- So each call only needs one extra thing: `maxVal`, the biggest value seen so far on this path.
- `dfs(node, maxVal)` returns the number of good nodes in that subtree.
- If the node is empty, return 0.
- If `node.val >= maxVal`, count 1, otherwise 0.
- Update `maxVal`, then add the counts from the left and right subtrees.
- Start with `dfs(root, root.val)`, so the root is always counted.

## Dry Run Takeaway
The max value travels down the tree, and the count of good nodes travels back up.
Example: `[3,1,4,3,null,1,5]` gives `4`.
- Node 3 (root): `3 >= 3` → good
- Node 1: `1 < 3` → not good
- Node 3 (under 1): `3 >= 3` → good
- Node 4: `4 >= 3` → good, max becomes 4
- Node 1 (under 4): `1 < 4` → not good
- Node 5: `5 >= 4` → good

## Pattern
**Tree DFS (carry the max value down the path)**: pass information from parent to child, then combine the answers from both sides.
Same pattern as Path Sum, but here we carry the max instead of the sum, and we check every node, not only leaves.

## Complexity
- **Time:** O(n), since every node is visited once.
- **Space:** O(h), where `h` is the tree height, because of the recursion stack. Worst case is O(n) for a skewed tree.

## Things to remember
- Use `>=`, not `>`. A value equal to the max is still good.
- `maxVal` belongs to one path only. The left side does not affect the right side.
- Return the count from each call and add it to `res`.

## Edge Cases
- One node: `[1]` → `1`
- All equal values: `[2,2,2]` → `3`
- Decreasing path: `[3,2,null,1]` → `1`
- All negative values: `[-1,-2,0]` → `2`