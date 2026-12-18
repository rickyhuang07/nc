class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        rows = len(heights)
        cols = len(heights[0])
        def dfs(r, c, visit, val):
            if r < 0 or c < 0 or r >= rows or c >= cols or heights[r][c] < val or (r, c) in visit:
                return False
            visit.add((r, c))
            dfs(r + 1, c, visit, heights[r][c])
            dfs(r + 1, c, visit, heights[r][c])
            dfs(r + 1, c, visit, heights[r][c])