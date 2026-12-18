class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        longest = 0
        cstr = set()
        left, right = 0, 0
        while right < len(s):
            if s[right] in cstr:
                left += 1
            cstr.add(s[right])
            right += 1
            longest = max(longest, right - left + 1)

        return longest

            
        