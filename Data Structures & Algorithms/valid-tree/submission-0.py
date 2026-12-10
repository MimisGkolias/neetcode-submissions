class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if not n:
            return False

        hashMap = collections.defaultdict(list)
        visit = set()

        for a,b in edges:
            hashMap[a].append(b)
            hashMap[b].append(a)
        
        def dfs(i, prev):
            if i in visit:
                return False
            
            visit.add(i)
            for j in hashMap[i]:
                if j == prev:
                    continue
                if not dfs(j, i):
                    return False
            return True
        
        return dfs(0, -1) and len(visit) == n