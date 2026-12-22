# Day 79: Design Add and Search Words Data Structure (LeetCode 211)

## Code Understanding
**Approach of code: (thinking when code)**
- Normal word lookup is slow if I scan every stored word, so I store words in a Trie (shared prefixes share one path).
- Each node has `children` (letter → node) and `end` (a word finishes here).
- `addWord`: walk letter by letter, create the node if it is missing, mark `end = True` at the last letter.
- `search`: walk letter by letter with `dfs(i, node)`.
  - Normal letter: go to that child, or return `False` if it is missing.
  - `.`: I don't know which letter it is, so try every child with DFS. If any child path works, return `True`.
- When all letters are used, the answer is `cur.end`, not just `True`, because the path must be a full word.

## Dry Run Takeaway
A `.` turns the single path into a branch: try all children, and one success is enough.

Words added: `bad`, `dad`, `mad`. Search `b..`:
- `b` → go to child `b` (only one path)
- `.` → try children of `b`: only `a`
- `.` → try children of `a`: only `d`
- All letters used → `end` is `True` → `True`

Search `.ad`:
- `.` → try `b`, `d`, `m` (the first branch that works wins)
- `b` → `a` → `d` → `end` is `True` → `True`

## Pattern
**Trie (Prefix Tree) + DFS (wildcard branching)**
Same Trie as Implement Trie; the only new part is DFS at `.`.

## Complexity
- **Time (addWord):** O(L), one step per letter.
- **Time (search):** O(L) with no dots; with dots it branches, but only into existing nodes. Worst case O(26^d · L) with d dots (here d ≤ 2, so it is small).
- **Space:** O(total letters stored), since shared prefixes are stored once.

## Things to remember
- A `.` means "try all children"; return `False` only after all children fail.
- At the end return `cur.end`, not `True` (searching `ba` when only `bad` exists must be `False`).
- Pass the next index (`j + 1`) into the recursive call, so DFS continues after the dot.
- A missing child on a normal letter means `False` immediately.

## Edge Cases
- `search("pad")` with no `p` branch → `False`
- `search("ba")` when only `bad` exists → `False` (prefix, not a full word)
- `search("...")` → matches any 3-letter word
- `search(".")` on an empty dictionary → `False`
- Same word added twice → no problem, `end` is just set again