class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        if amount == 0:
            return 0
        coins.sort()
        idx = len(coins) - 1
        total = 0
        res = 0
        while idx >= 0:
            total += coins[idx]
            res += 1
            if total == amount:
                return res
            if total > amount:
                total -= coins[idx]
                res -= 1
                idx -= 1
        return -1
            
            