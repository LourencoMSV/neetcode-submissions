class MedianFinder:

    def __init__(self):
        self.maxHeap = [] # small values like -3,-2,-1 = 3,2,1
        self.minHeap = [] # big values like 4,5,6

    def addNum(self, num: int) -> None:
        if not self.minHeap and not self.maxHeap:
            heapq.heappush(self.maxHeap,-num)
        else:
            if num > -self.maxHeap[0]:
                heapq.heappush(self.minHeap,num)
            else:
                heapq.heappush(self.maxHeap,-num)
        
        if len(self.maxHeap)>len(self.minHeap)+1:
            heapq.heappush(self.minHeap,-heapq.heappop(self.maxHeap))
        if len(self.minHeap)>len(self.maxHeap)+1:
            heapq.heappush(self.maxHeap,-heapq.heappop(self.minHeap))
        

    def findMedian(self) -> float:
        if len(self.maxHeap)>len(self.minHeap):
            return -self.maxHeap[0]
        elif len(self.minHeap)>len(self.maxHeap):
            return self.minHeap[0]
        else:
            return (-self.maxHeap[0]+self.minHeap[0])/2
        