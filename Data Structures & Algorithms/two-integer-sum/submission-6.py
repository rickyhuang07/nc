class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        A = []
        for i, num in enumerate(nums):
            A.append([num, i])
        A.sort()
        print(A)
        i, j = 0, len(nums) - 1
        while i < j:
            if A[i][0] + A[j][0] == target:
                return [i,j]
            elif A[i][0] + A[j][0] < target:
                i += 1
            else:
                j -= 1
        return []


        