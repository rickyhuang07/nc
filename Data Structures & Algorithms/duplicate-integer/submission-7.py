class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        recent: int
        new_list = sorted(nums)
        for i in range (len(new_list)):
            if recent == new_list[i]:
                return True
        return False
            
               
            
        