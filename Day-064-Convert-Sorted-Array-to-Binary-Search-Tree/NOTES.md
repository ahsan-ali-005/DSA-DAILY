# Day 64: Convert Sorted Array to Binary Search Tree (LeetCode 108)

## Code Understanding / Approach of code: (thinking when code)
- Array is sorted, so the middle element is the best root: half the values are smaller (left), half are bigger (right)
- This keeps the tree height-balanced
- `helper(l, r)` builds the tree for the part of the array from `l` to `r`
- Base case: `l > r` means no elements left, so return `None`
- Find the middle `m = (l + r) // 2` and make it the root
- Left child = `helper(l, m - 1)`, right child = `helper(m + 1, r)`
- Return `root`
- Start with `helper(0, len(nums) - 1)`

## Dry Run Takeaway
Every call picks the middle, then the same problem repeats on the left half and the right half.

`nums = [-10, -3, 0, 5, 9]`
- `helper(0, 4)`: m = 2, root = 0
- Left `helper(0, 1)`: m = 0, root = -10, its right child `helper(1, 1)` gives -3
- Right `helper(3, 4)`: m = 3, root = 5, its right child `helper(4, 4)` gives 9
- Result: `[0, -10, 5, null, -3, null, 9]` (valid answer)

## Pattern
**Divide and Conquer + Tree DFS** (pick the middle, build left and right halves recursively)
- Same middle-picking idea as Binary Search
- Same recursion style as Maximum Depth of Binary Tree

## Complexity
- **Time: O(n)**, each element becomes a node exactly once
- **Space: O(log n)**, recursion depth is the tree height (the output tree itself is not counted)

## Things to remember
- Use indices `l` and `r` instead of slicing `nums`, slicing copies the array and costs extra time and space
- Base case is `l > r`, not `l == r`, because a single element still needs a node
- Left uses `m - 1` and right uses `m + 1` because `m` is already used as the root
- Any middle works (left-middle or right-middle), so more than one answer is accepted

## Edge Cases
- `[1]` → `[1]`
- `[1, 3]` → `[3, 1]` or `[1, null, 3]`
- `[-10, -3, 0, 5, 9]` → `[0, -3, 9, -10, null, 5]` or `[0, -10, 5, null, -3, null, 9]`