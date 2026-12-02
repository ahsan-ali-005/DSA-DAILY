# Day 61: Invert Binary Tree (LeetCode 226)

## Code Understanding

**Approach of code:**
- Base case first: `if not root: return None`, an empty spot has nothing to invert.
- At the current node, swap `root.left` and `root.right` using a `tmp` variable.
- Call `invertTree` on the new left and new right to do the same job in every subtree.
- Return `root` so the caller gets the inverted tree.

## Dry Run Takeaway

The work at one node is only a swap. Recursion repeats that same swap at every node below it.

Tree `[2,1,3]`:
- At 2: left = 1, right = 3, swap, so left = 3, right = 1.
- Go to 3: both children are `None`, swap changes nothing.
- Go to 1: both children are `None`, swap changes nothing.
- Return 2, tree is now `[2,3,1]`.

## Pattern

**Tree DFS (Recursion, top-down)**: do the node's work first, then recurse into both children. Same family as Maximum Depth of Binary Tree (that one was bottom-up, this one is top-down).

## Complexity

- **Time: O(n)**, every node is visited exactly once.
- **Space: O(h)**, recursion stack depth equals the tree height (O(log n) balanced, O(n) for a skewed tree).

## Things to remember

- Swap `left` and `right` of the **same node**, don't swap values.
- The swap can be done before or after the recursive calls, both work. The only thing that matters is that every node gets swapped once.
- The tree is changed in place, so the return values of the recursive calls are not used. Only `return root` matters.
- Base case `if not root` protects against calling `.left` on `None`.

## Edge Cases

- `[] → []`
- `[1] → [1]`
- `[2,1,3] → [2,3,1]`
- `[1,2] → [1,null,2]`
- `[4,2,7,1,3,6,9] → [4,7,2,9,6,3,1]`