# [295. Find Median from Data Stream](https://leetcode.com/problems/find-median-from-data-stream/)

## Difficulty: 🔴 Hard

**Tags:** `Heap (Priority Queue)` `Two Pointers` `Design` `Sorting` `Data Stream`

---

## Problem Description

The **median** is the middle value of a sorted list. If the list has an even number of values, the median is the average of the two middle values.

- For `[2,3,4]`, the median is `3`.
- For `[2,3]`, the median is `(2 + 3) / 2 = 2.5`.

Implement the `MedianFinder` class:

- `MedianFinder()` creates an empty object.
- `void addNum(int num)` adds a number from the data stream.
- `double findMedian()` returns the median of all numbers added so far. Answers within `10^-5` of the actual value are accepted.

### Example 1

```
Input:
["MedianFinder", "addNum", "addNum", "findMedian", "addNum", "findMedian"]
[[], [1], [2], [], [3], []]

Output:
[null, null, null, 1.5, null, 2.0]

Explanation:
addNum(1)      -> [1]
addNum(2)      -> [1, 2]
findMedian()   -> 1.5
addNum(3)      -> [1, 2, 3]
findMedian()   -> 2.0
```

### Constraints

- `-10^5 <= num <= 10^5`
- There is at least one element before `findMedian` is called.
- At most `5 * 10^4` calls are made to `addNum` and `findMedian`.

### Follow-up

- If all numbers are in the range `[0, 100]`, how would you optimize your solution?
- If `99%` of all numbers are in the range `[0, 100]`, how would you optimize your solution?

---

## Solution

**Language:** Python3