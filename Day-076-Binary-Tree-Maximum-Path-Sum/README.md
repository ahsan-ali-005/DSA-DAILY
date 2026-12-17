# [124. Binary Tree Maximum Path Sum](https://leetcode.com/problems/binary-tree-maximum-path-sum/)

## Difficulty: 🔴 Hard

## Tags
`Dynamic Programming` `Tree` `Depth-First Search` `Binary Tree`

## Problem Description

Given the `root` of a binary tree, find the largest sum of any non-empty path.

A path is a sequence of nodes joined by edges, where each node appears at most once. It does not need to pass through the root.

### Example 1:

**Input:** `root = [1,2,3]`
**Output:** `6`
**Explanation:** The path `2 -> 1 -> 3` gives 2 + 1 + 3 = 6.

### Example 2:

**Input:** `root = [-10,9,20,null,null,15,7]`
**Output:** `42`
**Explanation:** The path `15 -> 20 -> 7` gives 15 + 20 + 7 = 42.

### Constraints:

- The number of nodes is in the range `[1, 3 * 10^4]`.
- `-1000 <= Node.val <= 1000`

## Solution

**Language:** Python3