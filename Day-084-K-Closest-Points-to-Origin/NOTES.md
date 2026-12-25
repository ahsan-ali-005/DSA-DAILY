# Day 84: K Closest Points to Origin (LeetCode 973)

## Code Understanding / Approach of code: (thinking when code)

- I need the `k` points with the smallest distance from `(0, 0)`.
- No need for square root, because comparing `x² + y²` gives the same order.
- Store each point as `[dist, x, y]`, so the heap orders by distance first.
- `heapify` turns the list into a min heap.
- Pop `k` times and add each `[x, y]` to the result.

## Dry Run Takeaway

The min heap always gives the closest remaining point first.

`points = [[3,3],[5,-1],[-2,4]]`, `k = 2`

- Distances: `[3,3] → 18`, `[5,-1] → 26`, `[-2,4] → 20`
- Pop 1: distance `18`, `res = [[3,3]]`, `k = 1`
- Pop 2: distance `20`, `res = [[3,3],[-2,4]]`, `k = 0`
- Stop and return `res`

## Pattern

**Heap (Top K Elements)**: same family as Kth Largest Element in an Array.

## Complexity

- **Time: O(n + k log n)**, because `heapify` is O(n) and each of the `k` pops is O(log n).
- **Space: O(n)**, because the heap stores all `n` points.

## Things to remember

- Skip `sqrt`; squared distance is enough for comparing.
- Python's `heapq` is a min heap, so no negative values are needed here.
- The heap stores `[dist, x, y]`, but the answer needs only `[x, y]`.

## Edge Cases

- `points = [[1,1]], k = 1` → `[[1,1]]`
- `k = len(points)` → all points
- `points = [[0,0],[1,1]], k = 1` → `[[0,0]]`
- `points = [[1,0],[0,1]], k = 2` → both points (same distance)