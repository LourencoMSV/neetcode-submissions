class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        maxHeap=[-n for n in nums]
        heapq.heapify(maxHeap)

        i=1
        while i<k:
            i+=1
            heapq.heappop(maxHeap)
        return -heapq.heappop(maxHeap)