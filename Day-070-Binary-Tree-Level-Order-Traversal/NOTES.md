# Day 70: Binary Tree Level Order Traversal (LeetCode 102)

## Code Understanding / Approach of code: (thinking when code)

- I need nodes level by level, so I use a queue (first in, first out).
- Start by putting `root` in the queue.
- At the start of each loop, `len(q)` tells how many items are in the current level.
- Pop exactly that many, save their values in `level`, and push their left and right children for the next level.
- Add `level` to `res` only if it is not empty.

## Dry Run Takeaway

Fix the queue length first, so the current level and the next level don't mix.

Example: `root = [3,9,20,null,null,15,7]`

- q = [3] → pop 3, push 9, 20 → level = [3]
- q = [9, 20] → pop both, push None, None, 15, 7 → level = [9, 20]
- q = [None, None, 15, 7] → skip None, pop 15, 7 and push their None children → level = [15, 7]
- q = [None, None, None, None] → level = [] → not added
- Result: [[3], [9, 20], [15, 7]]

## Pattern

**Tree BFS (Level Order Traversal)**

## Complexity

- **Time: O(n)**, every node is added to and removed from the queue once.
- **Space: O(n)**, the queue can hold a whole level, and the result stores all values.

## Things to remember

- BFS uses a queue (`popleft`), DFS uses recursion or a stack.
- `None` children go into the queue too, so check `if node` before using it.
- `if level` stops an empty list from being added at the end.

## Edge Cases

- `[]` → `[]`
- `[1]` → `[[1]]`
- `[1,2,null,3]` → `[[1],[2],[3]]`