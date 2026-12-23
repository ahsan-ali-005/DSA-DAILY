# [1046. Last Stone Weight](https://leetcode.com/problems/last-stone-weight/)

## Difficulty: 🟢 Easy

## Tags: `Array`, `Heap (Priority Queue)`

---

## Problem Description

You are given an array of integers `stones`, where `stones[i]` is the weight of the `i-th` stone.

On each turn, pick the two heaviest stones, with weights `x` and `y` where `x <= y`, and smash them together:

- If `x == y`, both stones are destroyed.
- If `x != y`, the stone of weight `x` is destroyed and the other one now weighs `y - x`.

The game ends when at most one stone is left. Return the weight of the last stone, or `0` if no stones are left.

### Example 1:

```
Input: stones = [2,7,4,1,8,1]
Output: 1
Explanation:
Smash 8 and 7 -> [2,4,1,1,1]
Smash 4 and 2 -> [2,1,1,1]
Smash 2 and 1 -> [1,1,1]
Smash 1 and 1 -> [1]
```

### Example 2:

```
Input: stones = [1]
Output: 1
```

### Constraints:

- `1 <= stones.length <= 30`
- `1 <= stones[i] <= 1000`

---

## Solution

**Language:** Python3