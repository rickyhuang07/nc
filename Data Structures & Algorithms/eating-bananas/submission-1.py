class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        piles.sort()
        for i in range (1, piles[-1] + 1):
            count = 0
            for pile in piles:
                count += math.ceil(pile / i)
            if count <= h:
                return i
        return 0