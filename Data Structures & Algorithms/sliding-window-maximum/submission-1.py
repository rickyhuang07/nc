class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        res = []
        left = 0
        right = k
        prevmax = -float('inf')
        while right <= len(nums):
            maximum = nums[right - 1]
            if nums[left] == prevmax:
                maximum = max(maximum, prevmax)
            else:
                for i in range (left, right):
                    maximum = max(maximum, nums[i])
            res.append(maximum)
            left += 1
            right += 1
        return res


        