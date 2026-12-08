class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        hashMap = collections.defaultdict(list)
        visit = set()

        for a, b in  prerequisites:
            hashMap[b].append(a)

        def dfs(a):
            if a in visit:
                return False
            
            visit.add(a)
            for nei in hashMap[a]:
                if not dfs(nei):
                    return False
            visit.remove(a)
            hashMap[a] = []
            return True
        
        for course in range(numCourses):
            if not dfs(course):
                return False
        return True
            
