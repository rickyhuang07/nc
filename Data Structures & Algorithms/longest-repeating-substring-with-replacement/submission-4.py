class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        counter = k
        maxstreak = 0
        curr = s[0]
        l, r = 0, 0
        while r < len(s):
            maxstreak = max(maxstreak, r - l + 1)
            if s[r] != curr:
                counter -= 1
                if counter == -1:
                    l += 1
                    r = l - 1
                    counter = k
            r += 1
        return maxstreak
