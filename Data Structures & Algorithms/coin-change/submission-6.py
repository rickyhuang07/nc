class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        res = float('inf')
        def dfs(total, count):
            nonlocal res
            if total < 0:
                return
            if total == 0:
                res = min(res, count)
                return
            for c in coins:
                dfs(total - c, count + 1)
        dfs(amount, 0)
        if res == float('inf'):
            return -1
        return res
            
            