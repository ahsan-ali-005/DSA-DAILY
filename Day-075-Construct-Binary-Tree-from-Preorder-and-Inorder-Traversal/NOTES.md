# Day 75: Construct Binary Tree from Preorder and Inorder Traversal (LeetCode 105)

## Code Understanding / Approach of code: (thinking when code)

- Preorder is `Root → Left → Right`, so it tells which node is the root.
- Inorder is `Left → Root → Right`, so it tells what goes on the left and right of that root.
- Store every inorder value with its index in a hash map to find the root fast.
- Keep one pointer `self.pre` on preorder, pointing to the next root.
- `build(left, right)` builds a subtree from that inorder range. If `left > right`, return `None`.
- Create the root, move the pointer, then build the left subtree first and the right subtree second.

## Dry Run Takeaway

**Preorder picks the root, inorder splits the tree.**

`preorder = [3,9,20,15,7]`, `inorder = [9,3,15,20,7]`

- `build(0, 4)`: root `3`, left range `(0, 0)`, right range `(2, 4)`
- `build(0, 0)`: root `9`, both sides empty
- `build(2, 4)`: root `20`, left range `(2, 2)`, right range `(4, 4)`
- `build(2, 2)`: root `15`, leaf
- `build(4, 4)`: root `7`, leaf

## Pattern

**Divide and Conquer (Tree DFS) + Hash Map**, same Divide and Conquer idea as Convert Sorted Array to Binary Search Tree (pick the root, recurse on both halves).

## Complexity

- **Time: O(n)**, because each node is created once and each index lookup is O(1).
- **Space: O(n)**, for the hash map and the recursion stack.

## Things to remember

- `self.pre` only moves forward, so preorder never needs slicing.
- Build left before right, because that is the preorder order.
- The `left` and `right` values are inorder indexes, not node values.
- Searching with `inorder.index()` or slicing lists can make it O(n²).

## Edge Cases

- `preorder = [-1], inorder = [-1]` → `[-1]`
- `preorder = [1,2,3], inorder = [3,2,1]` → `[1,2,null,3]` (only left children)
- `preorder = [1,2,3], inorder = [1,2,3]` → `[1,null,2,null,3]` (only right children)