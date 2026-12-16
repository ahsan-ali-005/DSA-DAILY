# [105. Construct Binary Tree from Preorder and Inorder Traversal](https://leetcode.com/problems/construct-binary-tree-from-preorder-and-inorder-traversal/)

## Difficulty: 🟡 Medium

## Tags
`Array` `Hash Table` `Divide and Conquer` `Tree` `Binary Tree`

## Problem Description

You are given two integer arrays, `preorder` and `inorder`, which are the preorder and inorder traversals of the same binary tree. Build the tree and return its root.

### Example 1:

```
Input: preorder = [3,9,20,15,7], inorder = [9,3,15,20,7]
Output: [3,9,20,null,null,15,7]
```

### Example 2:

```
Input: preorder = [-1], inorder = [-1]
Output: [-1]
```

### Constraints:

- `1 <= preorder.length <= 3000`
- `inorder.length == preorder.length`
- `-3000 <= preorder[i], inorder[i] <= 3000`
- All values are unique.
- Every value in `inorder` also appears in `preorder`.
- `preorder` and `inorder` are valid traversals of the same tree.

## Solution

**Language:** Python3