class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        cstr = set()
        for c in s:
            cstr.add(c)
        return len(cstr)

            
        