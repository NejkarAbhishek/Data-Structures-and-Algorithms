class Solution:
    def solve(self, board: list[list[str]]) -> None:
        """
        Do not return anything, modify board in-place instead.
        """
        ROWS, COLS = len(board), len(board[0])
        visit = set()

        neighbors=[[0,1],[0,-1],[1,0],[-1,0]]

        def dfs(r,c,visit,o_cords):

            if (min(r,c) < 0 or
                r == ROWS or
                c == COLS or
                (r,c) in visit or
                board[r][c] == "X"):
                return
            visit.add((r,c))
            o_cords.append([r, c])
            dfs(r+1,c,visit,o_cords)
            dfs(r-1,c,visit,o_cords)
            dfs(r,c+1, visit, o_cords)
            dfs(r,c-1, visit, o_cords)


        for r in range(ROWS):
            for c in range(COLS):
                if board[r][c] == "O" and (r, c) not in visit:
                    o_cords=[]
                    dfs(r, c, visit, o_cords)
                    surrounded = True
                    for tr, tc in o_cords:
                        for dr, dc in neighbors:
                            row, col = tr + dr, tc + dc
                            if not (0 <= row < ROWS and 0 <= col < COLS):
                                surrounded = False

                    if surrounded:
                        for tr, tc in o_cords:
                            board[tr][tc] = "X"
   