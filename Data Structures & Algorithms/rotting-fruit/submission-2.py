class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        ROWS, COLUMNS = len(grid), len(grid[0])
        minutes, freshFruits = 0, 0
        queue = deque()
        directions = [[0, 1], [0, -1], [1, 0], [-1, 0]]

        for r in range(ROWS):
            for c in range(COLUMNS):
                if grid[r][c] == 2:
                    queue.append((r, c))
                if grid[r][c] == 1:
                    freshFruits += 1
        
        while queue and freshFruits:
            for i in range(len(queue)):
                r, c = queue.popleft()
                for dr, dc in directions:
                    nr, nc = r+dr, c+dc
                    if (nr < 0 or nr == ROWS or nc < 0 or nc == COLUMNS or
                        grid[nr][nc] != 1):
                        continue

                    grid[nr][nc] = 2
                    queue.append((nr, nc))
                    freshFruits -= 1
            minutes += 1
        return -1 if freshFruits else minutes






















        # ROWS, COLUMNS = len(grid), len(grid[0])
        # queue = deque()
        # directions = [[0, -1], [0, +1], [1, 0], [-1, 0]]
        # minutes, totalFresh = 0, 0

        # for r in range(ROWS):
        #     for c in range(COLUMNS):
        #         if grid[r][c] == 2:
        #             queue.append((r, c))
        #         if grid[r][c] == 1:
        #             totalFresh += 1

        # while queue and totalFresh:           
        #     for i in range(len(queue)):
        #         r, c = queue.popleft() 
        #         for dr, dc in directions:
        #             nr, nc = r+dr, c+dc
                    
        #             if (nr < 0 or nr == ROWS or nc < 0 or nc == COLUMNS or 
        #                 grid[nr][nc] != 1):
        #                 continue
        #             grid[nr][nc] = 2
        #             totalFresh -= 1
        #             queue.append((nr, nc))
        #     minutes += 1

        # return -1 if totalFresh else minutes
