class Solution:
    def rob(self, nums: List[int]) -> int:
        n = len(nums)
        dp = [-1] * n
        def dfs(i):
            if i >= n:
                return 0
            if dp[i] != -1:
                return dp[i]
            dp[i] = max(dfs(i + 2), dfs(i + 3))
        dfs(0)
        return max(dp[n-1], dp[n-2])
            
            
