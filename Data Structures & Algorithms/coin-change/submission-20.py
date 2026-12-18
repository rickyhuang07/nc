class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        res = 1e9
        def dfs(total):
            nonlocal res
            if total == 0:
                return 0
            for c in coins:
                if total - c >= 0:
                    res = min(res, 1 + dfs(total - c))
            return res
        dfs(amount)
        if res == 1e9:
            return -1
        return res
            