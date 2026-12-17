class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        row,column = 0, len(matrix[0])-1
        
        while row< len(matrix) and column>= 0:
         val = matrix[row][column]
         if val== target:
            return True
         elif val< target:
            row +=1
         else:
            column -=1
        return False