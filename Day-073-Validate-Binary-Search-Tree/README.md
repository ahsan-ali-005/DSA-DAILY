# [98. Validate Binary Search Tree](https://leetcode.com/problems/validate-binary-search-tree/)

## Difficulty: 🟡 Medium

## Tags: Tree, Depth-First Search, Binary Search Tree, Binary Tree

## Problem Description

Given the `root` of a binary tree, determine whether it is a valid binary search tree (BST).

A valid BST follows these rules:

- Every node in the left subtree has a value strictly less than the current node's value.
- Every node in the right subtree has a value strictly greater than the current node's value.
- Both the left and right subtrees are also valid BSTs.

### Example 1:

```
Input: root = [2,1,3]
Output: true
```

### Example 2:

```
Input: root = [5,1,4,null,null,3,6]
Output: false
Explanation: The root is 5, but its right child is 4.
```

### Constraints:

- The number of nodes is in the range `[1, 10^4]`.
- `-2^31 <= Node.val <= 2^31 - 1`

## Solution

**Language:** Python3