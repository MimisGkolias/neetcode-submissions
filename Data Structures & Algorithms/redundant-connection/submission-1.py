class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        hashMap = collections.defaultdict(list)

        def dfs(curr, target):
            if curr in visit:
                return False
            if curr == target:
                return True
            visit.add(curr)
            for neighbor in hashMap[curr]:
                if dfs(neighbor, target): 
                    return True
            return False

        for a, b in edges:
            visit = set()
            if dfs(a, b):
                return [a, b]
            hashMap[a].append(b)
            hashMap[b].append(a)























        # hashMap = collections.defaultdict(list)

        # def dfs(curr, target):
        #     if curr == target:
        #         return True
        #     if curr in visit:
        #         return False
        #     visit.add(curr)
        #     for neighbor in hashMap[curr]:
        #         if dfs(neighbor, target):
        #             return True
        #     return False

        
        # for a, b in edges:
        #     visit = set()

        #     if dfs(a, b):
        #         return [a, b]
            
        #     hashMap[a].append(b)
        #     hashMap[b].append(a)
    



