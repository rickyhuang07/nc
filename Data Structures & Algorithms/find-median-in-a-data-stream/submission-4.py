class MedianFinder:

    def __init__(self):
        self.minHeap = []
        self.maxHeap = []

    def addNum(self, num: int) -> None:
        heapq.heappush(maxHeap, -1 * num)
        if len(maxHeap) - len(minHeap) > 1:
            heapq.heappush(minHeap, -1 * heapq.heappop(maxHeap))
        

    def findMedian(self) -> float:
        if len(maxHeap) == len(minHeap):
            return (heapq.heappop(maxHeap) + heapq.heappop(minHeap)) / 2
        else:
            return heapq.heappop(maxHeap)        

        
        