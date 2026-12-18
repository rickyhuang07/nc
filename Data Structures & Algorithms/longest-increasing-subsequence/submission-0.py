class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        def dfs(i, j):
            if i == len(nums):
                return 0
            if nums[i] > nums[j] or j == -1:
                res = 1 + dfs(i, j + 1)
            else:
                res = dfs(i, j + 1)
            return res
        return dfs(0, -1)
            