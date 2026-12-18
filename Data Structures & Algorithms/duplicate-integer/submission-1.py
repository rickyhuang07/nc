class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        for i in range (1, len(nums)):
            if nums[i] == nums[0]:
                return False
        return True
            
        