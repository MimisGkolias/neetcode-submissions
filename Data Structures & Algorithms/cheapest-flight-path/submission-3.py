class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        # Bellman-Ford Algorithm
        prices = [float("inf")] * n
        prices[src] = 0

        for i in range(k + 1):
            tmpPrices = prices.copy()

            for s, d, p in flights: # s=source, d=destination, p=price
                if prices[s] == float("inf"):
                    continue
                if prices[s] + p < tmpPrices[d]:
                    tmpPrices[d] = prices[s] + p
            prices = tmpPrices

        return -1 if prices[dst] == float("inf") else prices[dst]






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
            
