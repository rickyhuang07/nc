class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        longest = 0
        left, right = 0, 0
        while right < len(s):
            if s[right] in s[left:right]:
                left += 1
            right += 1
            longest = max(longest, right - left)

        return longest

            
        