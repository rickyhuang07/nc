class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = [0] * 9
        cols = [0] * 9
        squares = [0] * 9

        for i in range (len(board)):
            for j in range (len(board[i])):
                if board[i][j] == '.':
                    continue
                if rows[i] & (1 << (board[i][j] - 1)):
                    return False
                if cols[j] & (1 << (board[i][j] - 1)):
                    return False
                if (1 << (board[i][j] - 1)) & squares[(i // 3) * 3 + (j // 3)]:
                    return False
                rows[i] |= (1 << board[i][j])
                cols[j] |= (1 << board[i][j])
                squares[(i // 3) * 3 + (j // 3)] |= (1 << board[i][j])
                
        
        return True