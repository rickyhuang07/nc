class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        dp = [-1] * (len(nums) + 1)
        dp[len(nums)] = 0
        def dfs(i, j):
            if dp[i] != -1:
                return dp[i]
            res = dfs(i + 1, j)
            if j == -1 or nums[i] > nums[j]:
                res = max(res, 1 + dfs(i + 1, i))
            dp[i] = res
            return res
        return dfs(0, -1)
            