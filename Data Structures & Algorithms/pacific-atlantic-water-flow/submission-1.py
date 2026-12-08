class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        ROWS, COLUMNS = len(heights), len(heights[0])
        res = []
        directions = [[1, 0], [-1, 0], [0, 1], [0, -1]]
        atlanticQueue, pacificQueue = deque(), deque()
        atlanticVisited, pacificVisited = set(), set()

        
        for r in range(ROWS):
            for c in range(COLUMNS):
                if r == 0 or c == 0:
                    pacificQueue.append((r, c))
                    pacificVisited.add((r, c))
                
                if r == ROWS-1 or c == COLUMNS-1:
                    atlanticQueue.append((r, c))
                    atlanticVisited.add((r, c))

        while pacificQueue:
            r, c = pacificQueue.popleft()
            for dr, dc in directions:
                nr, nc = r+dr, c+dc
                
                if (nr < 0 or nr == ROWS or nc < 0 or nc == COLUMNS or
                    heights[r][c] > heights[nr][nc] or (nr, nc) in pacificVisited):
                    continue
                
                pacificQueue.append((nr, nc))
                pacificVisited.add((nr, nc))
                
        while atlanticQueue:
            r, c = atlanticQueue.popleft()
            for dr, dc in directions:
                nr, nc = r+dr, c+dc
                
                if (nr < 0 or nr == ROWS or nc < 0 or nc == COLUMNS or
                    heights[r][c] > heights[nr][nc] or (nr, nc) in atlanticVisited):
                    continue
                
                atlanticQueue.append((nr, nc))
                atlanticVisited.add((nr, nc))
                
        for r in range(ROWS):
            for c in range(COLUMNS):
                if (r, c) in pacificVisited and (r, c) in atlanticVisited:
                    res.append([r, c])
        return res

















        ROWS, COLUMNS = len(heights), len(heights[0])
        res = []
        pacificQueue, atlanticQueue = deque(), deque()
        directions = [[0, 1], [0, -1], [1, 0], [-1, 0]]
        pacificVisited, atlanticVisited = set(), set()

        for r in range(ROWS):
            for c in range(COLUMNS):
                if r == 0 or c == 0:
                    pacificQueue.append((r, c))
                    pacificVisited.add((r, c))
                if r == ROWS-1 or c == COLUMNS - 1:
                    atlanticQueue.append((r, c))
                    atlanticVisited.add((r, c))

        while pacificQueue:
            r, c = pacificQueue.popleft()
            for dr, dc in directions:
                nr, nc = r+dr, c+dc
                if (nr < 0 or nr == ROWS or nc < 0 or nc == COLUMNS or
                    heights[r][c] > heights[nr][nc]) or (nr, nc)  in pacificVisited:
                    continue
                
                pacificVisited.add((nr, nc))                
                pacificQueue.append((nr, nc))

        while atlanticQueue:
            r, c = atlanticQueue.popleft()
            for dr, dc in directions:
                nr, nc = r+dr, c+dc
                if (nr < 0 or nr == ROWS or nc < 0 or nc == COLUMNS or
                    heights[r][c] > heights[nr][nc]) or (nr, nc) in atlanticVisited:
                    continue

                atlanticVisited.add((nr, nc))
                atlanticQueue.append((nr, nc))


        for r in range(ROWS):
            for c in range(COLUMNS):
                if (r, c) in pacificVisited and (r, c) in atlanticVisited:
                    res.append([r, c])
        return res
            
        