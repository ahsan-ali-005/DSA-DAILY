# Day 76: Binary Tree Maximum Path Sum (LeetCode 124)

## Code Understanding / Approach of code: (thinking when code)
- A path can start and end anywhere, so I check every node as the bending point.
- Get the best sum from the left and right sides first (bottom-up).
- If a side is negative, take `0` instead.
- Update the answer with `left + node + right`.
- Return `node + max(left, right)` to the parent, because a path can't split and also go up.

## Dry Run Takeaway
The sum used for the answer and the sum returned to the parent are different.

Tree: `[-10, 4, 2, 3, 5, null, -6]`

- Node 3 → bends: 3, returns: 3
- Node 5 → bends: 5, returns: 5
- Node 4 → bends: 3 + 4 + 5 = **12**, returns: 4 + 5 = 9
- Node -6 → bends: -6, returns: -6 (parent ignores it)
- Node 2 → bends: 2, returns: 2
- Node -10 → bends: 9 - 10 + 2 = 1, returns: -1
- Answer = **12**

## Pattern
**Tree DFS (Bottom-Up + Global Max)**, same pattern as Diameter of Binary Tree (543)

## Complexity
- **Time: O(n)**, because each node is visited once.
- **Space: O(h)**, because of the recursion stack (h = tree height).

## Things to remember
- Set `self.res = root.val`, not `0`.
- Use `max(dfs(...), 0)` to drop negative sides.
- Update `self.res` with both sides, but return only one.

## Edge Cases
- `[5]` → `5`
- `[-3]` → `-3`
- `[2, -1]` → `2`
- `[-2, -1]` → `-1`