# Day 74: Kth Smallest Element in a BST (LeetCode 230)

## Code Understanding
**Approach of code: (thinking when code)**
- BST inorder (left → node → right) gives values in sorted order, so the kth node visited is the answer.
- Use a `stack` instead of recursion, a `curr` pointer, and a counter `n = 0`.
- Go as far left as possible, pushing every node on the stack.
- Pop a node. It is the next smallest, so `n += 1`.
- If `n == k`, return `curr.val` (stop early, no need to finish the tree).
- Otherwise move to `curr.right` and repeat.
- Loop runs while `curr or stack`: either there is a node to go left into, or a node is waiting on the stack.

## Dry Run Takeaway
Pop order from the stack is the sorted order, and the right child is only visited after its parent is popped.

BST `[5, 3, 6, 2, 4]`, k = 3:
- Go left: stack = 5, 3, 2 → curr = None
- Pop 2 → n = 1 → curr = 2.right = None
- Pop 3 → n = 2 → curr = 3.right = 4
- Go left from 4: push 4 → curr = None
- Pop 4 → n = 3 → n == k → return **4**

## Pattern
**Inorder Traversal (iterative, with a stack)**
- Template: go left and push → pop and process → go right.
- BST + sorted order / kth → think inorder.

## Complexity
- **Time:** O(H + k). H steps to reach the leftmost node, then k pops.
- **Space:** O(H) for the stack.

## Things to remember
- My mistake: wrote `while curr and stack` instead of `while curr or stack`. At the start the stack is empty, so the loop never ran and the function returned `None`.
- The outer loop needs `or` because either `curr` or `stack` can still hold work.
- Do not return after the loop. The answer is returned inside, as soon as `n == k`.

## Edge Cases
- `root = [1], k = 1` → `1`
- `k = 1` → the leftmost node (smallest value)
- `k = n` → the rightmost node (largest value)
- Skewed tree (only left children) → stack grows to size n