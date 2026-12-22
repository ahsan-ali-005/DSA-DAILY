# Day 78: Implement Trie (Prefix Tree) (LeetCode 208)

## Code Understanding / Approach of code: (thinking when code)

- Store words letter by letter in nested dictionaries, so words with the same start share the same path.
- `insert`: start at the root, create the letter if it is missing, move into it, and mark the end with `"."`.
- `search`: follow each letter; if one is missing, return `False`. At the end, `"."` must be there.
- `startsWith`: same walk as `search`, but no `"."` check is needed.

## Dry Run Takeaway

A path in the trie only proves a prefix; the `"."` marker proves a full word.

- `insert("apple")` → path `a → p → p → l → e → "."`
- `search("apple")` → path exists and has `"."` → `True`
- `search("app")` → path exists but no `"."` → `False`
- `startsWith("app")` → path exists → `True`
- `insert("app")` → adds `"."` after the second `p`
- `search("app")` → `True`

## Pattern

**Trie (Prefix Tree)**: walk one dictionary level per character.

## Complexity

- **Time:** **O(L)** per operation, where L is the length of the word or prefix, because we visit each letter once.
- **Space:** **O(N)**, where N is the total number of letters inserted, in the worst case with no shared prefixes.

## Things to remember

- Always start again from the root: `d = self.trie`.
- Move down with `d = d[c]` after checking or creating the letter.
- `search` checks for `"."`, `startsWith` does not.

## Edge Cases

- `insert("apple")`, `search("app")` → `False`
- `insert("apple")`, `startsWith("apple")` → `True`
- `search("apples")` after `insert("apple")` → `False`
- Inserting the same word twice → trie stays the same