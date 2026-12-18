class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        piles.sort(reverse = True)
        initial = math.ceil(piles[0] / (h // len(piles)))
        for i in range (initial, 0, -1):
            count = 0
            for pile in piles:
                count += math.ceil(pile / i)
            if count > h:
                return i + 1
        return -1
        