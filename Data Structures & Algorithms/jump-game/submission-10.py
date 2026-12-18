class Solution:
    def canJump(self, nums: List[int]) -> bool:
        def dfs(idx):
            if idx >= len(nums) - 1:
                return True
            for i in range (1, nums[idx] + 1):
                if dfs(idx + i):
                    return True
            return False
        return dfs(0)