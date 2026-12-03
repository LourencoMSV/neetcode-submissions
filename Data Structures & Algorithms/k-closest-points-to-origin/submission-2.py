class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        
        aux = [] # (distance,p)

        for p in points:
            heapq.heappush(aux,(math.sqrt((p[0]-0)**2+(p[1]-0)**2),p))
        
        res = []
        while len(res)<k:
            res.append(heapq.heappop(aux)[1])
        return res