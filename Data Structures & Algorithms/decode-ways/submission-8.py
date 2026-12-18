class Solution:
    def numDecodings(self, s: str) -> int:
        dp = [-1] * len(s)
        def dfs(i):
            if i == len(s):
                return 1
            if s[i] == '0':
                return 0
            if dp[i] == -1:
                res = dfs(i + 1)
                dp[i] = res
            else:
                res = dp[i]
            if i < len(s) - 1:
                if 10 <= int(s[i:i+2]) <= 26:
                    if dp[i] == -1:
                        res += dfs(i + 2)
                        dp[i] = res
                    else:
                        res += dp[i]
            return res
        return dfs(0)
    
        