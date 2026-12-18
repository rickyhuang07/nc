class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        n = len(nums)
        dp = [-1] * (n + 1)
        dp[n] = 0
        for i in range (n - 1, -1, -1):
            if i == n - 1 or nums[i] > nums[i + 1]:
                dp[i] = 1 + dp[i + 1]
            else:
                dp[i] = 1
        return dp[0]
            

            