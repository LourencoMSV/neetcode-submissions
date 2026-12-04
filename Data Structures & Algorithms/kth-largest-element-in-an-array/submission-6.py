class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        maxHeap=[-n for n in nums]
        heapq.heapify(maxHeap)

        i=0
        res = None
        while i<k:
            i+=1
            res=-heapq.heappop(maxHeap)
        return res