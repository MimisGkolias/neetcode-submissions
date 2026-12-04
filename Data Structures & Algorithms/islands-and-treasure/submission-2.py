class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        ROWS, COLUMNS = len(grid), len(grid[0])
        visit = set()
        queue = deque()
        directions = [[0, -1], [0, 1], [-1, 0], [1, 0]]
        
        for r in range(ROWS):
            for c in range(COLUMNS):
                if grid[r][c] == 0:
                    queue.append((r, c))
                    visit.add((r,c))
        
        while queue:
            r, c = queue.popleft()
            
            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                if (nr < 0 or nr == ROWS or nc < 0 or nc == COLUMNS or 
                    (nr, nc) in visit or grid[nr][nc] == -1):
                    continue
                
                visit.add((nr, nc))
                grid[nr][nc] = grid[r][c] + 1
                queue.append((nr, nc))




        