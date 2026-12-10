# [236. Lowest Common Ancestor of a Binary Tree](https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-tree/)

## Difficulty: 🟡 Medium

## Tags: Tree, Depth-First Search, Binary Tree

## Problem Description

Given a binary tree and two of its nodes, `p` and `q`, find their lowest common ancestor (LCA).

The LCA is the deepest node that has both `p` and `q` in its subtree. A node counts as a descendant of itself.

### Example 1:

```
Input: root = [3,5,1,6,2,0,8,null,null,7,4], p = 5, q = 1
Output: 3
Explanation: 5 and 1 are on different sides of node 3.
```

### Example 2:

```
Input: root = [3,5,1,6,2,0,8,null,null,7,4], p = 5, q = 4
Output: 5
Explanation: 4 is below 5, so 5 is the LCA.
```

### Example 3:

```
Input: root = [1,2], p = 1, q = 2
Output: 1
```

### Constraints:

- The number of nodes is in the range `[2, 10^5]`.
- `-10^9 <= Node.val <= 10^9`
- All `Node.val` are unique.
- `p != q`
- Both `p` and `q` exist in the tree.

## Solution

### Language: Python3