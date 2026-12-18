class Solution:
    def findMin(self, nums: List[int]) -> int:
        left = 0
        right = len(nums)-1
        maximum = nums[(left + right) // 2]
        while left < right:
            middle = (left + right) // 2
            if nums[middle] < maximum:
                right = middle - 1
            else:
                left = middle + 1
                maximum = nums[middle]
        return nums[left + 1]
            

        