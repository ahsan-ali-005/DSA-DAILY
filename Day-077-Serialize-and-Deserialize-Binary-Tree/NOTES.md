# Day 77: Serialize and Deserialize Binary Tree (LeetCode 297)

## Code Understanding
**Approach of code:**
- Serialize: do a preorder DFS (node → left → right).
- If the node is `None`, append `"N"` and return. Otherwise append `str(node.val)`.
- Join the list with `","` to get one string.
- Deserialize: split the string by `","` into a list `val`.
- Keep a shared pointer `self.i` that moves forward on every read.
- If `val[self.i] == "N"`, move `i` forward and return `None`.
- Otherwise create a node, move `i` forward, then build `left`, then `right`.
- Reading order matches writing order, so the same tree comes back.

## Dry Run Takeaway
Null markers make a preorder string reversible. Without them, the tree shape is ambiguous.

Tree: `1` with left `2` and right `3`.
- Serialize: `1` → `2` → `N` → `N` → `3` → `N` → `N`
- String: `1,2,N,N,3,N,N`
- Deserialize: read `1` → make node
- Read `2` → make node → `N`, `N` → left subtree done
- Read `3` → make node → `N`, `N` → right subtree done

## Pattern
**Tree DFS (Preorder) with null markers**
Same pattern as Same Tree, where `None` has to be handled as a real case.

## Complexity
- **Time:** O(n), each node is visited once in both functions.
- **Space:** O(n), for the output list plus the recursion stack (O(h), up to O(n) for a skewed tree).

## Things to remember
- Always write a marker for `None`, or the tree can't be rebuilt.
- Serialize and deserialize must use the same traversal order.
- `self.i` must be shared across recursive calls, so it lives on `self` and not as a local variable.
- Move `i` forward in both branches (the `"N"` case and the node case).
- Convert back with `int(...)`, since the string holds text.

## Edge Cases
- `root = None` → `"N"` → `None`
- Single node `5` → `"5,N,N"`
- Negative value `-1` → `"-1,N,N"` (safe because we split on commas)
- Skewed tree → deep recursion, may hit the recursion limit