class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # Input: 9x9 Sudoku board 
        # Output: true/false if sudoku board is valid

        # Hash Set (One pass)
        # Intuition: instead of checking rows, columns, and 3x3 boxes separately
        # validate entire sudoku board in one single pass


        # for each cell, check if digit has already appeared in:
        # 1. same row
        # 2. same column
        # 3. same 3x3 box
        # track these using three hash sets:
        # 1. rows[r] keeps digits seen in row r, default dict mapping r -> set()
        # 2. cols[c] keeps digits seen in column c, default dict mapping c -> set()
        # 3. squares[(r//3), (c//3)] keeps digits in the 3x3 box

        ROWS = len(board)
        COLS = len(board[0])

        rows = defaultdict(set)
        cols = defaultdict(set)
        squares = defaultdict(set)

        for r in range(ROWS):
            for c in range(COLS):
                if board[r][c] == ".":
                    continue
                
                if (board[r][c] in rows[r] or board[r][c] in cols[c] or board[r][c] in squares[(r//3, c//3)]):
                    return False
                
                rows[r].add(board[r][c])
                cols[c].add(board[r][c])
                squares[(r//3, c//3)].add(board[r][c])
        return True
                






        