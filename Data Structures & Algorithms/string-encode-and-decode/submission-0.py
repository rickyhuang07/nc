class Solution:

    def encode(self, strs: List[str]) -> str:
        estr = ""
        for s in strs:
            estr = estr + s + str(len(s))
        return estr + "a" 
        

    def decode(self, s: str) -> List[str]:
        fstrs = []
        start = 0
        for i in range (len(s) - 1):
            if s[i].isdigit() and not s[i+1].isdigit():
                fstrs.append(s[start:i])
                start = i + 1
        return fstrs
