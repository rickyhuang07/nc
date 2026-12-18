class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        res = []
        left = 0
        right = k
        while right <= len(nums):
            maximum = nums[left]
            for i in range (left, right):
                maximum = max(maximum, nums[i])
            res.append(maximum)
            left += 1
            right += 1
        return res


        