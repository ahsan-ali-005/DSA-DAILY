# Day 66: Balanced Binary Tree (LeetCode 110)

## Code Understanding
Approach of code: (thinking when code)
- A tree is balanced only if every node is balanced, not just the root.
- So each node needs two answers from its children: is the subtree balanced, and how tall is it.
- `dfs` returns `[balanced, height]`. A null node returns `[True, 0]`, which is the base case.
- At each node: call `dfs` on left and right first (bottom-up).
- `balanced` is true only if the left is balanced, the right is balanced, and `abs(left height - right height) <= 1`.
- Height is `1 + max(left height, right height)`.
- The final answer is `dfs(root)[0]`.

## Dry Run Takeaway
Balance and height are found in the same pass, so the tree is walked only once.

Tree: `1 → left 2 → left 3`
- Node 3: both children null → `[True, 0]` each → returns `[True, 1]`
- Node 2: left = `[True, 1]`, right = `[True, 0]` → diff 1 → returns `[True, 2]`
- Node 1: left = `[True, 2]`, right = `[True, 0]` → diff 2 → returns `[False, 3]`
- Answer: `False`

## Pattern
**Tree DFS (bottom-up)**: each call returns more than one value (`[balanced, height]`), same bottom-up idea as Maximum Depth of Binary Tree.

## Complexity
- **Time: O(n)**, every node is visited exactly once.
- **Space: O(h)**, recursion stack depth equals the tree height (O(n) worst case for a skewed tree).

## Things to remember
- Don't compute height separately at every node. That makes it O(n²). Return the height together with the balanced flag.
- Check `left[0] and right[0]` too, not just the height difference. A subtree can be unbalanced deeper down even if the heights at this node look fine.
- Height of a null node is 0, not -1, so the base case is `[True, 0]`.

## Edge Cases
- `[]` → `True`
- `[1]` → `True`
- `[1,2,null,3]` → `False`
- `[3,9,20,null,null,15,7]` → `True`
- `[1,2,2,3,3,null,null,4,4]` → `False` (the imbalance is deeper down, not at the root)