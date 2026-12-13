# [1448. Count Good Nodes in Binary Tree](https://leetcode.com/problems/count-good-nodes-in-binary-tree/)

## Difficulty: 🟡 Medium

## Tags
`Tree` `Depth-First Search` `Breadth-First Search` `Binary Tree`

## Problem Description

Given the `root` of a binary tree, a node `X` is called **good** if no node on the path from the root to `X` has a value greater than `X`.

Return the number of good nodes in the tree.

### Example 1
```
Input: root = [3,1,4,3,null,1,5]
Output: 4
Explanation: The good nodes are the root 3, then 4, 5 and the lower 3.
```

### Example 2
```
Input: root = [3,3,null,4,2]
Output: 3
Explanation: Node 2 is not good because 3 on its path is greater.
```

### Example 3
```
Input: root = [1]
Output: 1
Explanation: The root is always good.
```

### Constraints
- The number of nodes in the tree is in the range `[1, 10^5]`.
- `-10^4 <= Node.val <= 10^4`

## Solution

**Language:** Python3