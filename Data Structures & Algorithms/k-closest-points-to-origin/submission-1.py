import math

class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        heap = []
        res = []

        for point in points:
            x1 = point[0]
            y1 = point[1]
            val = (math.sqrt((x1 - 0)**2 + (y1 - 0)**2))
            if len(heap) == k:
                if heap[0][0] < -val:
                    heapq.heappushpop(heap, (-val, [x1, y1]))
            else:
                heapq.heappush(heap, (-val, [x1, y1]))
        
        for _ in range(k):
            res.append(heapq.heappop(heap)[1])
        
        return res
