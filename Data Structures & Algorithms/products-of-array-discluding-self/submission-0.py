class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        flist = []
        prod = 1
        for num in nums:
            prod *= nums
        for num in nums:
            flist.append(prod/num)
        return flist
        