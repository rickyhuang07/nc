class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        def dfs(total):
            if total == 0:
                return 0
            for c in coins:
                if (total - c) >= 0:
                    res = min(res, 1 + dfs(total - c))
            return res
        return dfs(amount)
            
            