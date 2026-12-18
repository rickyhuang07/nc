class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        piles.sort(reverse = True)
        initial = piles[0]
        for i in range (initial, 0, -1):
            count = 0
            for pile in piles:
                count += math.ceil(pile / i)
            if count > h:
                return i + 1
        return -1
        