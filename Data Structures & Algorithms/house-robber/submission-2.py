class Solution:
    def rob(self, nums: List[int]) -> int:
        n = len(nums)
        dp = [0] * n
        def dfs(i, total):
            nonlocal n
            if i >= n:
                return
            total += nums[i]
            dp[i] = max(dp[i], total)
            dfs(i + 2, total)
            dfs(i + 3, total)
        dfs(0, 0)
        return max(dp[n - 1], dp[n - 2])
            
