class Solution:
    def solve(self, board: List[List[str]]) -> None:
        # DFS
        ROWS, COLUMNS = len(board), len(board[0])
        directions = [[1, 0], [-1, 0], [0, 1], [0, -1]]
        visit = set()
        
        def dfs(r, c):
            for dr, dc in directions:
                nr, nc = r+dr, c+dc
                if (nr < 0 or nr == ROWS or nc < 0 or nc == COLUMNS or
                    board[nr][nc] == 'X' or (nr, nc) in visit):
                    continue

                visit.add((nr, nc))
                dfs(nr, nc)


        
        for r in range(ROWS):
            for c in range(COLUMNS):
                if board[r][c] == "O" and (r == 0 or r == ROWS-1 or c == 0 or c == COLUMNS-1):
                    visit.add((r, c))
                    dfs(r, c)

        for r in range(ROWS):
            for c in range(COLUMNS):
                if board[r][c] == "O" and (r, c) not in visit:
                    board[r][c] = 'X'





        # # BFS
        # ROWS, COLUMNS = len(board), len(board[0])
        # directions = [[1, 0], [-1, 0], [0, 1], [0, -1]]
        # visit = set()

        # queue = deque()

        # for r in range(ROWS):
        #     for c in range(COLUMNS):
        #         if board[r][c] == "O" and (r == 0 or r == ROWS-1 or c == 0 or c == COLUMNS-1):
        #             queue.append((r, c))
        #             visit.add((r, c))
        
        # while queue:
        #     r, c = queue.popleft()
        #     for dr, dc in directions:
        #         nr, nc = r+dr, c+dc
        #         if (nr < 0 or nr == ROWS or nc < 0 or nc == COLUMNS or
        #             board[nr][nc] == 'X' or (nr, nc) in visit):
        #             continue
                
        #         queue.append((nr, nc))
        #         visit.add((nr, nc))
        
        # for r in range(ROWS):
        #     for c in range(COLUMNS):
        #         if board[r][c] == "O" and (r, c) not in visit:
        #             board[r][c] = 'X'
                

        