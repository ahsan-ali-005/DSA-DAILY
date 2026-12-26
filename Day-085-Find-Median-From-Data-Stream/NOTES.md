# Day 85: Find Median from Data Stream (LeetCode 295)

## Code Understanding / Approach of code: (thinking when code)

- Sorting after every new number is slow, and the median only needs the middle values.
- Split the numbers into two halves: `small` (max heap) and `large` (min heap).
- Python only has a min heap, so store negative values in `small`.
- Always push the new number into `small` first.
- If the biggest of `small` is greater than the smallest of `large`, move it to `large`.
- If one heap has 2 or more extra elements, move its top to the other heap.
- Median: top of the bigger heap, or the average of both tops if sizes are equal.

## Dry Run Takeaway

The median is always at the tops of the two heaps. (Heaps shown as real values.)

- add 1 → small = [1], large = []
- add 2 → small has 2 extra, move 2 → small = [1], large = [2]
- median → (1 + 2) / 2 = 1.5
- add 3 → 3 goes to small, but 3 > 2, so move it → small = [1], large = [2, 3]
- median → large is bigger → 2

## Pattern

**Two Heaps** (max heap for the smaller half, min heap for the larger half). It uses the same negation trick as Last Stone Weight.

## Complexity

- **Time:** `addNum` is **O(log n)** because of heap push/pop. `findMedian` is **O(1)** because it only reads the tops.
- **Space:** **O(n)** because every number is stored in one of the two heaps.

## Things to remember

- Multiply by -1 when pushing into `small` and again when reading from it.
- Every value in `small` must be less than or equal to every value in `large`.
- The size difference between the heaps must never be more than 1.

## Edge Cases

- `[5] → 5`
- `[1, 2] → 1.5`
- `[2, 2, 2] → 2`
- `[-1, -2, -3] → -2`