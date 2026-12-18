class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # we can use a sliding window approach
        substr = set()
        res = 0
        left = 0
        for i in range (len(self)):
            if s[i] in substr:
                left += 1
            substr.add(s[i])
            res = max(res, right - left)
        return res
            
