class TrieNode:
    def __init__(self):
        self.children = {}
        self.word = None

class Solution:
    def findWords(self, board: list[list[str]], words: list[str]) -> list[str]:
        root = TrieNode()
        for w in words:
            cur = root
            for ch in w:
                if ch not in cur.children:
                    cur.children[ch] = TrieNode()
                cur = cur.children[ch]
            cur.word = w

        rows, cols = len(board), len(board[0])
        res = []

        def dfs(r, c, parent):
            if r < 0 or c < 0 or r == rows or c == cols:
                return
            ch = board[r][c]
            if ch not in parent.children:
                return

            node = parent.children[ch]
            if node.word:
                res.append(node.word)
                node.word = None

            board[r][c] = "#"
            dfs(r + 1, c, node)
            dfs(r - 1, c, node)
            dfs(r, c + 1, node)
            dfs(r, c - 1, node)
            board[r][c] = ch

            if not node.children:
                del parent.children[ch]

        for r in range(rows):
            for c in range(cols):
                dfs(r, c, root)

        return res