# Day 82: Kth Largest Element in a Stream (LeetCode 703)

## Code Understanding / Approach of code: (thinking when code)

- I only need the top `k` largest numbers, so the rest can be thrown away.
- Keep them in a **min heap of size `k`**.
- The smallest of these top `k` sits at `minHeap[0]`, and that is the `k`th largest.
- In `__init__`: heapify `nums`, then pop until only `k` elements are left.
- In `add`: push `val`, pop the smallest if size is more than `k`, return `minHeap[0]`.

## Dry Run Takeaway

A new number stays only if it deserves a place in the top `k`.

`k = 3`, `nums = [4, 5, 8, 2]` (heap shown in sorted order)

- Start: remove 2, heap = `{4, 5, 8}`
- `add(3)`: 3 goes in and comes straight out, answer `4`
- `add(5)`: 4 is removed, heap = `{5, 5, 8}`, answer `5`
- `add(10)`: 5 is removed, heap = `{5, 8, 10}`, answer `5`
- `add(9)`: 5 is removed, heap = `{8, 9, 10}`, answer `8`

## Pattern

**Heap (Min Heap of size K)**, same heap idea as Last Stone Weight (there it was a max heap).

## Complexity

- **Time:** `__init__` is **O(n log n)** in the worst case (heapify, then up to `n - k` pops). Each `add` is **O(log k)** (one push and at most one pop).
- **Space:** **O(n)** for the starting array, which shrinks to **O(k)** elements in the heap.

## Things to remember

- For the `k`th **largest**, use a **min** heap.
- Python's `heapq` is a min heap by default.
- `minHeap[0]` reads the smallest without removing it.
- Duplicates count: it is not the `k`th distinct number.

## Edge Cases

- `k = 1, nums = [], add(-3)` → `-3`
- `k = 2, nums = [0], add(-1)` → `-1`
- `k = 1, nums = [5], add(5)` → `5`