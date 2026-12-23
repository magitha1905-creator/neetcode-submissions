class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for i in range(9):
            for j in range(9):
                if board[i][j] == ".":
                    continue
                num = board[i][j]
                board[i][j] = "."
                if num in board[i]:
                    return False
                for k in range(9):
                    if board[k][j] == num:
                        return False
                r = (i // 3) * 3
                c = (j // 3) * 3
                for x in range(r, r + 3):
                    for y in range(c, c + 3):
                        if board[x][y] == num:
                            return False
                board[i][j] = num
        return True