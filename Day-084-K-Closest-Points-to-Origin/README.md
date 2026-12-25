# [973. K Closest Points to Origin](https://leetcode.com/problems/k-closest-points-to-origin/)

### Difficulty: 🟡 Medium

### Tags: `Array` `Math` `Divide and Conquer` `Geometry` `Sorting` `Heap (Priority Queue)` `Quickselect`

---

## Problem Description

You are given an array `points`, where `points[i] = [xi, yi]` is a point on the X-Y plane, and an integer `k`. Return the `k` points that are closest to the origin `(0, 0)`.

Distance is the Euclidean distance. The answer can be returned in **any order**, and it is guaranteed to be unique (apart from the order).

### Example 1

```
Input: points = [[1,3],[-2,2]], k = 1
Output: [[-2,2]]
```

**Explanation:** The distance of `(1, 3)` is `√10` and of `(-2, 2)` is `√8`. Since `√8 < √10`, the closest point is `(-2, 2)`.

### Example 2

```
Input: points = [[3,3],[5,-1],[-2,4]], k = 2
Output: [[3,3],[-2,4]]
```

**Explanation:** `[[-2,4],[3,3]]` is also accepted.

### Constraints

- `1 <= k <= points.length <= 10^4`
- `-10^4 <= xi, yi <= 10^4`

---

## Solution

**Language:** Python3