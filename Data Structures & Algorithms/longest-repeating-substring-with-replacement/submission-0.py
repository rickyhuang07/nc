class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        counter = k
        maxstreak = 0
        curr = s[0]
        l, r = 0, 1
        while r < len(str):
            maxstreak = max(maxstreak, r - l)
            if s[r] != curr:
                counter -= 1
                if counter == 0:
                    l = r
                    counter = k
            r += 1
        return maxstreak
