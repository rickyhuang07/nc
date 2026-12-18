class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        def dfs(i, j):
            if i == len(nums):
                return 0
            if j == -1 or nums[i] > nums[j]:
                res = 1 + dfs(i, j + 1)
            else:
                res = dfs(i, j + 1)
            return res
        return dfs(0, -1)
            