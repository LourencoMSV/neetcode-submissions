class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        count = {} #Counter(tasks)
        for x in tasks:
            if x in count:
                count[x]+=1
            else:
                count[x]=1
        heap = [-cnt for cnt in count.values()]
        heapq.heapify(heap)
        t=0
        q=deque() #-count, idleTime
        while heap or q:
            t+=1
            if not heap:
                t = q[0][1]
            else:
                count =1+ heapq.heappop(heap)
                if count:
                    q.append([count,t+n])
            if q and q[0][1]==t:
                heapq.heappush(heap,q.popleft()[0])
        return t