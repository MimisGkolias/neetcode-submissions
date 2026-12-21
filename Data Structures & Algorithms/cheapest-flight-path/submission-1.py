class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        heap = [(0, src, 0)]
        visit = set()
        hashMap = collections.defaultdict(list)

        for flight in flights:
            hashMap[flight[0]].append((flight[1], flight[2]))

        stops = 0
        while heap:
            cost, src, stops = heapq.heappop(heap)
            if src == dst:
                return cost
            if stops > k:
                continue

            if (src, stops) in visit:
                continue
            visit.add((src, stops))
            for nei, c in hashMap[src]:
                heapq.heappush(heap, (cost+c, nei, stops+1))
        return -1
























        # Modified Djikstra
        heap = [(0, src, 0)]
        hashMap = collections.defaultdict(list)
        visit = set()

        for flight in flights:
            hashMap[flight[0]].append((flight[1], flight[2]))

        while heap:
            cost, src, stops = heapq.heappop(heap)
            if src == dst:
                return cost

            if stops == k + 1:
                continue
            if (src, stops) in visit:
                continue
            visit.add((src, stops))
            for nei, c in hashMap[src]:
                heapq.heappush(heap, (cost+c, nei, stops+1))
        return -1
            
