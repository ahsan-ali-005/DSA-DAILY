# Day 71: Binary Tree Right Side View (LeetCode 199)

## Code Understanding / Approach of code: (thinking when code)
- I need only one node from each level: the rightmost one.
- Level by level means BFS with a queue.
- `qLen = len(q)` tells how many nodes are in the current level.
- Add left child first, then right, so the last node of the level is the rightmost.
- If `i == qLen - 1`, save that node's value.

## Dry Run Takeaway
The last node popped in each level is the one visible from the right.

Tree: `[1,2,3,4,5]`
- Level 1: queue `[1]` → see `1`
- Level 2: queue `[2,3]` → see `3`
- Level 3: queue `[4,5]` → see `5`
- Result: `[1,3,5]`

## Pattern
**Tree BFS (Level Order Traversal)**, same pattern as 102 Binary Tree Level Order Traversal.

## Complexity
- **Time: O(n)**, each node is visited once.
- **Space: O(n)**, the queue can hold a whole level.

## Things to remember
- Only following `.right` is wrong, because a left node is visible when the right side ends early.
- Store `qLen` before the loop, since the queue grows while looping.
- Append `node.val`, not `node`.

## Edge Cases
- `[]` → `[]`
- `[1]` → `[1]`
- `[1,null,3]` → `[1,3]`
- `[1,2]` → `[1,2]`