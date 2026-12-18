class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        res = []
        l, r = 0, len(matrix) - 1
        while l < r:
            for i in range (l, r):
                res.append(matrix[l][i])
            for i in range (l + 1, r):
                res.append(matrix[i][r])
            for i in range (r - 1, l - 1, -1):
                res.append(matrix[r][i])
            for i in range (r - 1, l, -1):
                res.append(matrix[l][i])
            l += 1
            r -= 1
        if l == r:
            res.append(matrix[(len(matrix) - 1) // 2][(len(matrix)-1) // 2])
        return res

