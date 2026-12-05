class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        ROWS, COLUMNS = len(grid), len(grid[0])
        directions = [[0, 1], [0, -1], [1, 0], [-1, 0]]
        queue = deque()

        for r in range(ROWS):
            for c in range(COLUMNS):
                if grid[r][c] == 0:
                    queue.append((r, c))

        while queue:
            r, c = queue.popleft()
            
            for dr, dc in directions:
                nr, nc = r+dr, c+dc
                if (nr < 0 or nr == ROWS or nc < 0 or nc == COLUMNS or
                    grid[nr][nc] != 2147483647):
                    continue
                grid[nr][nc] = grid[r][c] + 1
                queue.append((nr, nc))






















        # ROWS, COLUMNS = len(grid), len(grid[0])
        # queue = deque()
        # directions = [[0, -1], [0, 1], [-1, 0], [1, 0]]
        
        # for r in range(ROWS):
        #     for c in range(COLUMNS):
        #         if grid[r][c] == 0:
        #             queue.append((r, c))
        
        # while queue:
        #     r, c = queue.popleft()
            
        #     for dr, dc in directions:
        #         nr, nc = r + dr, c + dc
        #         if (nr < 0 or nr == ROWS or nc < 0 or nc == COLUMNS or 
        #             grid[nr][nc] != 2147483647):
        #             continue
                
        #         grid[nr][nc] = grid[r][c] + 1
        #         queue.append((nr, nc))




        