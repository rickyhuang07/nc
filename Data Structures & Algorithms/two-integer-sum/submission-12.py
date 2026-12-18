class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        A = {}
        for i, num in enumerate(nums):
            A[num] = i
        for i in range (len(nums)):
            curr = target - nums[i]
            if A.get(curr) != i or A.get(curr) != "None":
                return [min(i, A.get(curr), max(i, A.get(curr)))]
        return []


        