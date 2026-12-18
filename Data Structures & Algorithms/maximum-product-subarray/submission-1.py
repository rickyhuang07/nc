class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        res = -float('inf')
        n = len(nums)
        for i in range (n):
            for j in range (i + 1, n + 1):
                prod = 1
                for k in range (i, j):
                    prod *= nums[k]
                res = max(res, prod)
        return res