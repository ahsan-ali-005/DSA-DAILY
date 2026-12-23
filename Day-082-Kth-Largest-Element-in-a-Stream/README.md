# [703. Kth Largest Element in a Stream](https://leetcode.com/problems/kth-largest-element-in-a-stream/)

## Difficulty: 🟢 Easy

## Tags
`Tree` `Design` `Binary Search Tree` `Heap (Priority Queue)` `Binary Tree` `Data Stream`

---

## Problem Description

Design a class that finds the `k`th largest element in a stream of numbers. This means the `k`th largest in sorted order, not the `k`th distinct element.

Implement the `KthLargest` class:

- `KthLargest(int k, int[] nums)` initializes the object with `k` and the starting numbers `nums`.
- `int add(int val)` adds `val` to the stream and returns the `k`th largest element so far.

### Example 1:

```
Input:
["KthLargest", "add", "add", "add", "add", "add"]
[[3, [4, 5, 8, 2]], [3], [5], [10], [9], [4]]

Output:
[null, 4, 5, 5, 8, 8]
```

### Example 2:

```
Input:
["KthLargest", "add", "add", "add", "add"]
[[4, [7, 7, 7, 7, 8, 3]], [2], [10], [9], [9]]

Output:
[null, 7, 7, 7, 8]
```

### Constraints:

- `0 <= nums.length <= 10^4`
- `1 <= k <= nums.length + 1`
- `-10^4 <= nums[i] <= 10^4`
- `-10^4 <= val <= 10^4`
- At most `10^4` calls will be made to `add`.

---

## Solution

**Language:** Python3