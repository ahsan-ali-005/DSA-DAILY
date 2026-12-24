# Day 83: Kth Largest Element in an Array (LeetCode 215)

## Code Understanding / Approach of code: (thinking when code)
- kth largest is at index `len(nums) - k` in a sorted array.
- No need to sort everything, only find what belongs at that index.
- Pick a random pivot and split into three parts: smaller, equal, bigger.
- If the target index is in the equal part, return the pivot.
- Otherwise search only the side that holds the target.

## Dry Run Takeaway
Equal values are grouped together, so duplicates are handled in one pass.

`nums = [3,1,3,2,3]`, `k = 2`
- `target = 5 - 2 = 3`
- Suppose pivot = 3
- After partition: `[1,2 | 3,3,3]`
- Equal part is index 2 to 4, target 3 is inside, so return `3`

## Pattern
**Quickselect (Three-Way Partitioning)**

## Complexity
- **Time: O(n) average**, because we continue on only one side. Worst case O(n²), very unlikely with a random pivot.
- **Space: O(1)**, partitioning is done in place.

## Things to remember
- A fixed pivot is slow on sorted input.
- `<=` puts all duplicates on one side, which is also slow.
- When swapping with `gt`, don't move `i`, the new value is not checked yet.

## Edge Cases
- `nums = [1], k = 1` → `1`
- `nums = [2,2,2,2], k = 3` → `2`
- `nums = [1,2,3,4,5], k = 1` → `5`
- `nums = [-1,-5,-3], k = 3` → `-5`