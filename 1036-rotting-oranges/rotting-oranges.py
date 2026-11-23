class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        visit = set()
        neighbors = [[0,1],[0,-1],[1,0],[-1,0]]

        def bfs(q, time):                          
            while q:
                rotten = False
                for _ in range(len(q)):            
                    tr,tc = q.popleft()
                    for dr,dc in neighbors:
                        row, col = tr+dr, tc+dc
                        if (min(row,col) < 0 or
                            row == ROWS or
                            col == COLS or
                            grid[row][col] == 0 or
                            grid[row][col] == 2 or
                            (row,col) in visit):
                            continue
                        q.append((row,col))
                        visit.add((row,col))
                        grid[row][col] = 2
                        rotten = True
                if rotten:
                    time+=1
            return time

        q = collections.deque()                    
        for r in range(ROWS):    
            for c in range(COLS):
                if grid[r][c] == 2:
                    q.append((r,c))
                    visit.add((r,c))

        res = bfs(q, 0)                            

        for r in range(ROWS):                      
            for c in range(COLS):
                if grid[r][c] == 1:
                    return -1
        return res