class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        visit = set()
        heap = [(grid[0][0], 0, 0)]
        directions = [[0, -1], [0, 1], [1, 0], [-1, 0]]
        
        while heap:
            altitude, x, y = heapq.heappop(heap)
            if (x, y) in visit:
                continue
            if (x == len(grid[0]) - 1) and (y == len(grid) - 1):
                return altitude
            visit.add((x, y))
            for direction in directions:
                dx, dy = direction[0], direction[1]
                nx, ny = x+dx, y+dy
                if nx < 0 or nx == len(grid[0]) or ny < 0 or ny == len(grid) or (nx, ny) in visit:
                    continue
                heapq.heappush(heap, (max(altitude, grid[nx][ny]), nx, ny))
        return altitude



















        visit = set()
        heap = [(grid[0][0], 0, 0)]
        directions = [[0, 1], [0, -1], [-1, 0], [1, 0]]

        while heap:
            altitude, x, y = heapq.heappop(heap)
            if (x, y) in visit:
                continue
            if (x == len(grid[0]) - 1) and (y == len(grid) - 1):
                return altitude
            
            visit.add((x, y))
            for direction in directions:
                dx, dy = direction[0], direction[1]
                nx, ny = x+dx, y+dy
                if nx < 0 or nx == len(grid[0]) or ny < 0 or ny == len(grid) or (nx, ny) in visit:
                    continue
                heapq.heappush(heap, (max(grid[nx][ny], altitude), nx, ny))
        return highest
                
                
            