class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        hashMap = collections.defaultdict(list)
        for a, b in edges:
            hashMap[a].append(b)
            hashMap[b].append(a)
        
        visit = set()
        res = 0
        def dfs(curr):
            if curr in visit:
                return
            visit.add(curr)
            for node in hashMap[curr]:
                dfs(node)
        
        for node in range(n):
            if node not in visit:
                res += 1
                dfs(node)

        return res