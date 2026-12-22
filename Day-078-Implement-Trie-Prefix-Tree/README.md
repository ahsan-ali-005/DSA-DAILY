# [208. Implement Trie (Prefix Tree)](https://leetcode.com/problems/implement-trie-prefix-tree/)

## Difficulty: 🟡 Medium

## Tags
`Hash Table` `String` `Design` `Trie`

## Problem Description

A **trie** (prefix tree) is a tree-like data structure used to store strings and look them up by prefix, for example in autocomplete and spell checking.

Implement the `Trie` class:

- `Trie()` creates an empty trie.
- `void insert(String word)` adds `word` to the trie.
- `boolean search(String word)` returns `true` if `word` was inserted before, otherwise `false`.
- `boolean startsWith(String prefix)` returns `true` if any inserted word starts with `prefix`, otherwise `false`.

### Example 1

```
Input:
["Trie", "insert", "search", "search", "startsWith", "insert", "search"]
[[], ["apple"], ["apple"], ["app"], ["app"], ["app"], ["app"]]

Output:
[null, null, true, false, true, null, true]

Explanation:
Trie trie = new Trie();
trie.insert("apple");
trie.search("apple");   // true
trie.search("app");     // false
trie.startsWith("app"); // true
trie.insert("app");
trie.search("app");     // true
```

### Constraints

- `1 <= word.length, prefix.length <= 2000`
- `word` and `prefix` consist only of lowercase English letters.
- At most `3 * 10^4` calls in total will be made to `insert`, `search` and `startsWith`.

## Solution

**Language:** Python3