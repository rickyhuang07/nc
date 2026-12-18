class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        n = len(nums)
        dp = [[99999999] * (n + 1) for _ in range (n + 1)]
        res = -float('inf')
        for i in range (n):
            for j in range (i + 1, n + 1):
                if dp[i][j-1] != 99999999:
                    dp[i][j] = dp[i][j-1] * nums[j-1]
                else:
                    dp[i][j] = nums[j-1]
                res = max(res, dp[i][j])
        return res