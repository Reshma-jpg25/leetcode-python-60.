class Solution:
    def isValidSudoku(self, board):
        rows=set(); cols=set(); boxes=set()
        for r in range(9):
            for c in range(9):
                v=board[r][c]
                if v==".": continue
                b=(r//3,c//3,v)
                if (r,v) in rows or (c,v) in cols or b in boxes: return False
                rows.add((r,v)); cols.add((c,v)); boxes.add(b)
        return True
