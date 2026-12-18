class Solution:
    def canJump(self, nums: List[int]) -> bool:
        def dfs(idx):
            if idx == len(nums) - 1:
                return True
            if idx >= len(nums):
                return False
            for i in range (1, nums[idx] + 1):
                return dfs(idx + i)
            
        return dfs(0)
