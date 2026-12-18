class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        res = []
        # initialize leftmax, rightmax
        n = len(nums)
        leftmax, rightmax = [0] * n , [0] * n
        leftmax[0] = nums[0]
        rightmax[n - 1] = nums[n -1]
        for i in range (1, n):
            if i % k == 0:
                leftmax[i] = nums[i]
            else:
                leftmax[i] = max(leftmax[i - 1], nums[i])
            if (n - 1 - i) % k == 0:
                rightmax[n - 1 - i] = nums[n - 1 - i]
            else:
                rightmax[n - 1 - i] = max(rightmax[n - i], nums[n - 1 - i])
        left, right = 0, k - 1
        while right < n:
            res.append(max(rightmax[left], leftmax[right]))
            left += 1
            right += 1
        return res
        
            

        