class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        res = float('inf')
        def dfs(total):
            nonlocal res
            if total == 0:
                return 0
            for c in coins:
                if (total - c) >= 0:
                    res = min(res, 1 + dfs(total - c))
            return res
        final = dfs(amount)
        if final == float('inf'):
            return -1
        return final
            
            