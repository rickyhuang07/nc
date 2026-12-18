class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        n = len(nums)
        dp = [] * (n + 1)
        dp[n] = 0
        nums.append(1e4)
        for i in range (n - 1, -1, -1):
            if nums[i] < nums[i + 1]:
                dp[i] = 1 + dp[i + 1]
            else:
                dp[i] = 1
        return dp[0]
            

            