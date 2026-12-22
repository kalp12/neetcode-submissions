class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        n = len(matrix)
        m = len(matrix[0])
        row_flag = False
        col_flag = False
        for r in range(n):
            for c in range(m):
                if matrix[r][c] == 0:
                    if r == 0:
                        row_flag = True
                    if c == 0:
                        col_flag = True
                    elif r != 0 and c != 0:
                        matrix[r][0] = 0
                        matrix[0][c] = 0

        for r in range(1, n):
            for c in range(1, m):
                if matrix[r][0] == 0 or matrix[0][c] == 0:
                    matrix[r][c] = 0
        if row_flag: matrix[0] = [0] * m
        if col_flag:
            for r in range(n):
                matrix[r][0] = 0