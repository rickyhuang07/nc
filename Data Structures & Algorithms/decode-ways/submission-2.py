class Solution:
    def numDecodings(self, s: str) -> int:
        res = 0
        def dfs(i):
            nonlocal res
            if i == 0:
                return 0
            if i == len(s) - 1:
                return 1
            res += dfs(i + 1)
            if 10 <= int(s[i:i+2]) <= 26:
                res += dfs(i + 2)
        dfs(int(s[0]))
        return res
        