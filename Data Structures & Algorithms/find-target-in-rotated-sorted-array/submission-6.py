class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l, r = 0, len(nums) - 1
        while l < r:
            m = (l + r) // 2
            if nums[m] > nums[r]:
                l = m + 1
            else:
                r = m
        leastidx = l
        print (leastidx)
        
        def bsearch(left: int, right: int, targ: int, arr: List[int]) -> int:
            while left <= right:
                mid = (left + right) // 2
                if arr[mid] == targ:
                    return arr[mid]
                elif arr[mid] < targ:
                    left = mid + 1
                else:
                    right = mid - 1
            return -1

        if bsearch(0, leastidx, target, nums) != -1:
            return bsearch(0, leastidx - 1, target, nums)
        else:
            return bsearch(leastidx, len(nums) - 1, target, nums)

        
        

        