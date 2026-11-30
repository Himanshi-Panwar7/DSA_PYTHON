class Solution:
    def setZeroes(self, matrix: list[list[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """
        rows= len(matrix)
        columns= len(matrix[0])
        first_row_zero=False
        first_column_zero=False
        for i in range(rows):
            for j in range(columns):
                if matrix[i][j]==0 :
                    if i==0:
                        first_row_zero=True
                    if j==0:
                        first_column_zero=True
                    matrix[i][0]=0
                    matrix[0][j]=0
        for i in range(1,rows):
            for j in range(1,columns):
                if matrix[i][0]==0 or matrix[0][j]==0:
                    matrix[i][j]=0
        if(first_row_zero):
            for j in range(columns):
                matrix[0][j]=0
        if(first_column_zero):
            for i in range(rows):
                matrix[i][0]= 0       
        

