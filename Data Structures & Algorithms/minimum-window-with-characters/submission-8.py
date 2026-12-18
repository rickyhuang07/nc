class Solution:
    def minWindow(self, s: str, t: str) -> str:
        targ, count = {}, {}
        for c in t:
            targ[c] = 1 + targ.get(c, 0)
        shortest = len(s)
        shortstring = s
        l = 0
        for r in range (len(s)):
            count[s[r]] = 1 + count.get(s[r], 0)
            flag = False
            for char in targ:
                if targ[char] == count.get(char, 0):
                    flag = True
            while flag:
                count[s[l]] -= 1
                l += 1
                for char in targ:
                    if targ[char] != count.get(char, 0):
                        flag = False
            if r - l + 1 < shortest:
                shortest = r - l + 1
                shortstring = s[l:r]
        return shortstring
        
            

            
