class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        longest = 0
        streak = 1
        hash = set()
        if not nums:
            return 0
        for num in nums:
            hash.add(num)
        for num in hash:
            if num - 1 in hash:
                streak  += 1
            else:
                longest = max(streak, longest)
                streak = 1
        longest = max(streak, longest)
        return longest



        