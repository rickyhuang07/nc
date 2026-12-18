class MedianFinder:

    def __init__(self):
        self.minHeap = []
        self.maxHeap = []

    def addNum(self, num: int) -> None:
        if num <= -1 * heapq.heappop(self.maxHeap) or not maxHeap:
            heapq.heappush(self.maxHeap, -1 * num)
        elif num > -1 * heapq.heappop(self.maxHeap) or not minHeap:
            heapq.heappush(self.minHeap, num)
        if len(self.maxHeap) - len(self.minHeap) > 1:
            heapq.heappush(self.minHeap, -1 * heapq.heappop(self.maxHeap))
        if len(self.minHeap) - len(self.maxheap) > 1:
            heapq.heappush(self.maxHeap, -1 * heapq.heappop(self.maxHeap))
        

    def findMedian(self) -> float:
        if len(self.maxHeap) == len(self.minHeap):
            return ((-1 * heapq.heappop(self.maxHeap)) + heapq.heappop(self.minHeap)) / 2
        else:
            return (-1) * heapq.heappop(self.maxHeap)        

        
        