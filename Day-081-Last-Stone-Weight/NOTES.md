# Day 81: Last Stone Weight (LeetCode 1046)

## Code Understanding / Approach of code: (thinking when code)

- Every turn needs the two heaviest stones, and the collection keeps changing, so use a max heap.
- Python's `heapq` is a min heap, so store every weight as a negative number.
- Build the heap once with `heapify`.
- While more than one stone is left, pop two stones.
- If they are different, push the difference back (still negative).
- Append `0` so that an empty heap also returns a valid answer.

## Dry Run Takeaway

With negative values, the smallest number in the heap is the heaviest stone.

`stones = [2,7,4,1,8,1]`

- Heap holds `-8, -7, -4, -2, -1, -1`
- Pop `-8, -7` → push `-1` → weights `4,2,1,1,1`
- Pop `-4, -2` → push `-2` → weights `2,1,1,1`
- Pop `-2, -1` → push `-1` → weights `1,1,1`
- Pop `-1, -1` → push nothing → weights `1`
- One stone left → return `1`

## Pattern

**Heap (Max Heap)**: repeatedly take the largest item from a changing collection.

## Complexity

- **Time: O(n log n)**: at most n - 1 smashes, and each heap pop or push costs O(log n).
- **Space: O(n)**: `stones = [-s for s in stones]` creates a new list.

## Things to remember

- `heapq` is a min heap only, so negate values to get a max heap.
- `first` is the heavier stone, so `first - second` is already negative.
- `second > first` means the two weights are different.
- `abs()` turns the stored negative value back into a weight.

## Edge Cases

- `[1]` → `1`
- `[3,3]` → `0`
- `[10,4]` → `6`