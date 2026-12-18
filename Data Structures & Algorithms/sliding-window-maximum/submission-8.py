class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        res = []
        left, right = 0, 0
        h = []
        heapq.heapify(h)
        while right < len(nums):
            heapq.heappush(h, (-nums[right], right))
            right += 1
            while len(h) < k:
                heapq.heappush(h, (-nums[right], right))
                right += 1
            while h[0][1] < left:
                heapq.heappop(h)
            res.append(-h[0][0])
            left += 1
        return res


        