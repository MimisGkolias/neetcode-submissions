class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        preMap = collections.defaultdict(list)
        res = []
        visit = set() 
        done = set()

        for crs, preq in prerequisites:
            preMap[crs].append(preq)
        
        def dfs(crs):
            if crs in visit:
                return False
            if crs in done:
                return True
            
            visit.add(crs)
            for preq in preMap[crs]:
                if not dfs(preq):
                    return False
            visit.remove(crs)

            done.add(crs)
            res.append(crs)
            return True
        
        for crs in range(numCourses):
            if not dfs(crs):
                return []
        return res
