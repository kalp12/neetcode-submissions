class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        min_row = min_col = 0
        max_row, max_col = len(matrix), len(matrix[0])
        out = []
        row = 0
        while min_row < max_row and min_col < max_col:
            # right
            for col in range(min_col, max_col):
                out.append(matrix[row][col])
            min_row += 1
            # down
            for row in range(min_row, max_row):
                out.append(matrix[row][col])
            max_col -= 1

            if min_col < max_col and min_row < max_row:
                # left
                for col in range(max_col - 1, min_col - 1, -1):
                    out.append(matrix[row][col])
                max_row -= 1
                # up
                for row in range(max_row - 1, min_row - 1, -1):
                    out.append(matrix[row][col])
                min_col += 1
        return out