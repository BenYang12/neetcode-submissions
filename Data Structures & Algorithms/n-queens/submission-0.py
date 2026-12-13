class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        # Given integer n, return all distinct solutions to n-queens puzzle
        # maintain col of previous queens we already placed 
        # cols = set
        # PosDiag = set -> (r + c)
        # negDiag = set ->  (r - c)


        # Brute Force Alg
        # 1. row by row -> place in one column

        col = set()
        posDiag = set() #(r + c)
        negDiag = set() #(r - c)
        res = []
        board = [["."] * n for i in range(n)]

        def backtrack(r):
            if r == n:
                copy = ["".join(row) for row in board]
                res.append(copy)
                return
            

            for c in range(n):
                if c in col or (r + c) in posDiag or (r - c) in negDiag:
                    continue
                

                # backtracking
                col.add(c)
                posDiag.add(r + c)
                negDiag.add(r - c)
                board[r][c] = "Q"

                backtrack(r + 1)

                col.remove(c)
                posDiag.remove(r + c)
                negDiag.remove(r - c)
                board[r][c] = "."

        backtrack(0)
        return res




        