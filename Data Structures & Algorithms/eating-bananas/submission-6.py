class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        piles.sort(reverse = True)
        initial = piles[0]
        left, right = 1, initial
        while left <= right:
            count = 0
            mid = (left + right) // 2
            for pile in piles:
                count += math.ceil(pile / mid)
            if count == h:
                return mid
            elif count > h:
                right = mid - 1
            else:
                left = mid + 1
        return (left + right) // 2
        