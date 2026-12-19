class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        visit = set()
        heap = [(0, 0)]
        res = 0

        while heap:
            distance, index = heapq.heappop(heap)
            curr = points[index]
            if index in visit:
                continue
            
            visit.add(index)
            res += distance
            if len(visit) == len(points):
                return res
            for i, point in enumerate(points):
                heapq.heappush(heap, ((abs(curr[0] - points[i][0]) + abs(curr[1] - points[i][1])), i))
        
        return -1



















        visit = set()
        heap = [(0, 0)]
        res = 0

        while heap:
            distance, index = heapq.heappop(heap)
            if index in visit:
                continue

            curr = points[index]
            visit.add(index)
            res += distance

            if len(visit) == len(points):
                return res

            for j in range(len(points)):
                nei = points[j]
                if j in visit:
                    continue
                heapq.heappush(heap, ((abs(curr[0] - nei[0]) + abs(curr[1] - nei[1])), j))

        return res
                
        
        