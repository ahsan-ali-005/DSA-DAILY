# [297. Serialize and Deserialize Binary Tree](https://leetcode.com/problems/serialize-and-deserialize-binary-tree/)

**Difficulty:** Hard 🔴

**Tags:** String, Tree, Depth-First Search, Breadth-First Search, Design, Binary Tree

## Problem Description

Serialization is the process of converting a data structure into a sequence of bits so it can be stored or sent across a network, and rebuilt later.

Design an algorithm to serialize and deserialize a binary tree. There is no restriction on how your algorithm works. You only need to make sure that a binary tree can be serialized to a string, and that string can be deserialized back to the original tree structure.

**Clarification:** The input/output format is the same as how LeetCode serializes a binary tree. You do not have to follow this format, so please be creative and come up with different approaches yourself.

### Example 1

```
Input: root = [1,2,3,null,null,4,5]
Output: [1,2,3,null,null,4,5]
```

### Example 2

```
Input: root = []
Output: []
```

### Constraints

- The number of nodes in the tree is in the range `[0, 10^4]`.
- `-1000 <= Node.val <= 1000`

## Solution

**Language:** Python3