class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        max = 1
        streak = 1
        single = list(dict.fromkeys(nums))
        single.sort()
        for i in range (1, len(single)):
            if single[i] == 1 + single[i-1]:
                streak += 1
            else:
                max = (max, streak)
                streak = 1

        return max



        