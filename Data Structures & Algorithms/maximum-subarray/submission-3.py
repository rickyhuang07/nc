class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        def dfs(i, flag):
            if i == len(nums) - 1:
                if flag:
                    return max(0, nums[i])
                return nums[i]
            if flag:
                return max(0, nums[i] + dfs(i + 1, True))
            return max(nums[i] + dfs(i + 1, True), dfs(i + 1, False))
        return dfs(0, False)