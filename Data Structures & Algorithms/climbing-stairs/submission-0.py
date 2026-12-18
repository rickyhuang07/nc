class Solution:
    def climbStairs(self, n: int) -> int:
        def dfs(total):
            if total >= n:
                return total == n
            return dfs(total + 1) + dfs(total + 2)
        return dfs(0)
