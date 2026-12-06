# 73. Set Matrix Zeroes - Given an m x n integer matrix matrix, if an element is 0, set its entire row and column to 0's.
#                         You must do it in place.

from typing import List             # Brute Force Solution - Time Col. - O(n x m) * O(n x m) + O(n x m)
class Solution1:
    def markRow(self, row, matrix, m):
        for i in range(m):
            if matrix[row][i] != 0:
                matrix[row][i] = -1

    def markColumn(self, column, matrix, n):
        for j in range(n):
            if matrix[j][column] != 0:
                matrix[j][column] = -1

    def setMatrixZeroes(self, matrix:List[List[int]])->None:
        n = len(matrix)
        m = len(matrix[0])

        for i in range(n):
            for j in range(m):
                if matrix[i][j] == 0:
                    self.markRow(i, matrix, m)
                    self.markColumn(j, matrix, n)

        for i in range(n):
            for j in range(m):
                if matrix[i][j] == -1:
                    matrix[i][j] = 0

        return matrix

        #---------- Better Solution - Time Col. - O(2 x n x m), Space Col. - O(n) + O(m)
class Solution2:
    def setZeroes_Better_Solution(self, matrix:List[List[int]])->None:
        n = len(matrix)
        m = len(matrix[0])
        rows = [0] * n       # keeps track of every row which has a 0
        cols = [0] * m       # keeps track of every column which has a 0
        for i in range(n):
            for j in range(m):
                if matrix[i][j] == 0:
                    rows[i] = 1
                    cols[j] = 1

        for i in range(n):
            for j in range(m):
                if rows[i] == 1 or cols[j] == 1:
                    matrix[i][j] = 0
        return matrix

        #---------- Optimal Solution - Time Col. - O(n x m), Space Col. - O(1)
    def setMatrixZeroes_Optimal_Soln(self, matrix:List[List[int]]) -> None:
        n = len(matrix)
        m = len(matrix[0])

        col0 = 1
        for i in range(n):
            for j in range(m):
                if matrix[i][j] == 0:   # we consider the 0'th column as our 0 marking pointer for rows,
                    matrix[i][0] = 0    # and we mark it 0 as we encounter a 0 in any of the rows
                    if j != 0:
                        matrix[0][j] = 0
                    else:
                        col0 = 0

        for i in range(1, n):
            for j in range(1, m):
                if matrix[i][j] != 0:
                    # check for col and row
                    if matrix[0][j] == 0 or matrix[i][0] == 0:
                        matrix[i][j] = 0

        if matrix[0][0] == 0:
            for j in range(m):
                matrix[0][j] = 0
        if col0 == 0:
            for i in range(n):
                matrix[i][0] = 0
        return matrix
        
sol = Solution2()
# print(sol.setMatrixZeroes_Optimal_Soln([[1,1,1,1],[1,0,1,1],[1,1,0,1],[1,0,0,1]]))
