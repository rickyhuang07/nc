class TrieNode:
    def __init__(self):
        self.children = {}
        self.end = False
    
    def addWord(self, word: str):
        cur = self
        for c in word:
            if c not in self.children:
                self.children[c] = TrieNode()
            cur = self.children[c]
        cur.end = True

class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        rows = len(board)
        cols = len(board[0])
        visited = set()
        res = set()
        root = TrieNode()
        for word in words:
            root.addWord(word)

        def dfs(r, c, root, curWord):
            if root.end:
                res.add(curWord)
                return
            if r < 0 or c < 0 or r >= rows or c >= cols or board[r][c] not in root.children or (r, c) in visited:
                return
            visited.add((r, c))
            dfs(r + 1, c, root.children[board[r][c]], curWord + board[r][c])
            dfs(r - 1, c, root.children[board[r][c]], curWord + board[r][c])
            dfs(r, c + 1, root.children[board[r][c]], curWord + board[r][c])
            dfs(r, c - 1, root.children[board[r][c]], curWord + board[r][c])
            visited.remove((r, c))

            

            

        for i in range(rows):
            for j in range(cols):
                dfs(i, j, "")
        return list(res)

        

        
        
