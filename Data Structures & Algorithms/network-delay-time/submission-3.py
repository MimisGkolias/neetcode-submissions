class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        hashMap = collections.defaultdict(list)
        heap = []
        visit = set()
        res = 0

        for a, b, c in times:
            hashMap[a].append([c, b])
        
        heapq.heappush(heap, [0, k])
        while heap:
            time, node = heapq.heappop(heap)
            if node in visit:
                continue
            visit.add(node)
            res = max(res, time)
            for nei_time, nei in hashMap[node]:
                heapq.heappush(heap, [nei_time+time, nei])
        return res if len(visit) == n else -1





















    
        # hashMap = collections.defaultdict(list)
        # heap = []
        # visit = set()

        # for a, b, c in times:
        #     hashMap[a].append([c, b])
        
        # heapq.heappush(heap, [0, k])
        # res = 0
        # while heap:
        #     time, node = heapq.heappop(heap)
        #     if node in visit:
        #         continue
        #     visit.add(node)
        #     res = max(res, time)
        #     for nei_time, nei in hashMap[node]:
        #         if nei not in visit:
        #             heapq.heappush(heap, [time + nei_time, nei])
        
        # return res if len(visit) == n else -1