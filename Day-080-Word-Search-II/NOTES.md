# Day 80: Word Search II (LeetCode 212)

## Code Understanding
**Approach of code:**
- Searching the grid once per word repeats the same work, so put all words in one Trie.
- Store the full word at the node where it ends (`node.word`), so no path needs rebuilding.
- Start a DFS from every cell, carrying the current Trie node.
- If the cell's letter is not a child of the current node, stop. This is the pruning.
- If the node holds a word, add it to the result and set `node.word = None` so it isn't added twice.
- Mark the cell `#`, explore up/down/left/right, then restore the letter (backtrack).
- After exploring, if the node has no children left, delete it from its parent so dead branches are skipped later.

## Dry Run Takeaway
The Trie decides which paths are worth walking, and deleting finished branches keeps the search fast.

`board = [["o","a"],["h","t"]]`, `words = ["oat","oath"]`
- Trie: o → a → t (word "oat") → h (word "oath")
- Start at (0,0) `o` → child of root, move to node o, mark `#`
- Go right to (0,1) `a` → child of o, move to node a
- Go down to (1,1) `t` → node t holds "oat" → add it, set word to None
- From t, go left to (1,0) `h` → node h holds "oath" → add it
- h has no children → delete h from t
- Back at t: no children → delete t from a; same for a and o
- Trie is now empty, so later cells stop immediately

## Pattern
**Trie + Backtracking (Grid DFS)**
Same pattern as Design Add and Search Words Data Structure (211) and Implement Trie (208), now combined with the Word Search grid DFS.

## Complexity
- **Time:** O(m · n · 4 · 3^(L−1)). Every cell starts a DFS, and each step has at most 3 new directions (not the one we came from); L is the longest word length.
- **Space:** O(total letters in all words) for the Trie, plus O(L) recursion depth.

## Things to remember
- Many words searched at once → build a Trie.
- Mark → explore → restore is the grid backtracking template.
- Set `node.word = None` after adding a word, or duplicates appear.
- Delete empty Trie nodes after exploring, or large inputs can time out.
- Check bounds before reading `board[r][c]`.

## Edge Cases
- `board = [["a"]], words = ["a"]` → `["a"]`
- `board = [["a"]], words = ["aa"]` → `[]` (a cell can't be reused)
- `board = [["a","b"],["c","d"]], words = ["abcb"]` → `[]`
- A word reachable by two different paths → added once
- Word longer than the number of cells → `[]`