class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        l, r = 0, len(matrix) - 1
        while l < r:
            for i in range (r - l):
                top, bottom = l, r
                topLeft = matrix[top][l + i]
                matrix[top][l + i] = matrix[bottom][l + i]
                matrix[bottom][l + i] = matrix[bottom][r - i]
                matrix[bottom][r - i] = matrix[top][r - i]
                matrix[top][r - i] = topLeft
            l += 1
            r -= 1
        


