class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        if not word or not board:
            return False
        visited = [[False for _ in range(len(board[0]))] for _ in range(len(board))]
        def dfs(x, y, idx):
            if idx == len(word):
                return True
            if x < 0 or y < 0 or x >= len(board) or y >= len(board[0]) or visited[x][y] or word[i]!= board[x][y]:
                return False
            visited[x][y] = True
            if board[x][y] == word[idx]:
                dfs(x + 1, y, idx + 1)
                dfs(x - 1, y, idx + 1)
                dfs(x, y + 1, idx + 1)
                dfs(x, y - 1, idx + 1)
            return False
            


        for i in range(len(board)):
            for j in range(len(board[0])):
                if dfs(i, j, 0):
                    return True
        return False
