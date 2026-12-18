class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        cstr = set()
        left, right = 0, 0
        while right < len(s):
            if cstr.contains(s[right]):
                cstr.remove(s[left])
                left += 1
            cstr.add(s[right])
            right += 1

        return right - left + 1

            
        