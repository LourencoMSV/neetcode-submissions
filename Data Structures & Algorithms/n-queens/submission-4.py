class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        

        res = []
        cols = set()
        posDiag = set() # (r+c) is constant
        negDiag = set() # (r-c) is constant
        board = [["." for _ in range(n)] for _ in range(n)]

        def dfs(r,board):
            if r == n:
                res.append(["".join(row) for row in board])
                return

            for c in range(n):
                if c in cols or (r+c) in posDiag or (r-c) in negDiag:
                    continue
                cols.add(c)
                posDiag.add(r+c)
                negDiag.add(r-c)
                board[r][c]="Q"
                dfs(r+1,board)
                cols.remove(c)
                posDiag.remove(r+c)
                negDiag.remove(r-c)
                board[r][c]="."
        dfs(0,board)
        return res


            
