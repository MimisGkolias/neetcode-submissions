class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        heap = []

        for stone in stones:
            heapq.heappush(heap, -stone)
        
        while len(heap) > 1:
            x = heapq.heappop(heap)
            y = heapq.heappop(heap)

            if x == y:
                continue
            heapq.heappush(heap, x-y)

        return -heap[0] if heap else 0
            



















        # heap = []

        # for stone in stones:
        #     heapq.heappush(heap, -stone)
        
        # while len(heap) > 1:
        #     val1 = (heapq.heappop(heap))
        #     val2 = (heapq.heappop(heap))

        #     if val1 == val2:
        #         continue
        #     heapq.heappush(heap, val1 - val2)
        # return -heap[0] if heap else 0