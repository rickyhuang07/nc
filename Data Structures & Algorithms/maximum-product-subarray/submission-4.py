class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        n = len(nums)

        dp = [[1] * (n + 1) for _ in range(n)]
        res = -float('inf')

        for i in range(n):
            dp[i][i + 1] = nums[i]

            for j in range(i + 2, n + 1):
                dp[i][j] = dp[i][j - 1] * nums[j - 1]
                res = max(res, dp[i][j])

            res = max(res, dp[i][i + 1])

        return res