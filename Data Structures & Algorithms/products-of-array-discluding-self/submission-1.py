class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        flist = []
        prod = 1
        for num in nums:
            prod *= num
        for num in nums:
            flist.append(prod/num)
        return flist
        