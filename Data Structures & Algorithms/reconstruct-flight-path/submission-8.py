class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:

        # Hierholzer's Algorithm
        hashMap = collections.defaultdict(list)
        res = []

        for a, b in tickets:
            hashMap[a].append(b)
        for i in hashMap:
            hashMap[i].sort(reverse=True)
        
        def dfs(curr):
            while hashMap[curr]:
                dfs(hashMap[curr].pop())
            res.append(curr)
        
        dfs('JFK')
        return res[::-1]        




        # Backtracking - inefficient solution
        hashMap = collections.defaultdict(list)
        res = ['JFK']

        for a, b in tickets:
            hashMap[a].append(b)
        for i in hashMap:
            hashMap[i].sort()
        
        def dfs(curr):
            if len(res) == len(tickets) + 1:
                return True

            for i, dest in enumerate(list(hashMap[curr])):
                hashMap[curr].pop(i)
                res.append(dest)
                if dfs(dest):
                    return True
                hashMap[curr].insert(i, dest)
                res.pop()
            return False
        
        dfs('JFK')
        return res
