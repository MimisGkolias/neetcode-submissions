class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        ROWS, COLUMNS = len(grid), len(grid[0])
        res = 0
        visit = set()

        def dfs(r, c):
            if (r < 0 or r == ROWS or c < 0 or c == COLUMNS or
                (r, c) in visit or grid[r][c] == 0):
                return 0
            
            visit.add((r, c))
            return 1 + dfs(r, c+1) + dfs(r, c-1) + dfs(r+1, c) + dfs(r-1, c)
        
        for r in range(ROWS):
            for c in range(COLUMNS):
                res = max(res, dfs(r, c))
        return res

























        ROWS, COLUMNS = len(grid), len(grid[0])
        visit = set()
        maxArea = 0

        def dfs(r, c):
            if r < 0 or c < 0 or r == ROWS or c == COLUMNS or (r,c) in visit or grid[r][c] == 0:
                return 0
            
            visit.add((r,c))
            return 1 + dfs(r, c+1) + dfs(r, c-1) + dfs(r-1, c) + dfs(r+1, c)

        for r in range(ROWS):
            for c in range(COLUMNS):
                maxArea = max(maxArea, dfs(r, c))
        return maxArea
                    
            
            