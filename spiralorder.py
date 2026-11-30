class Solution:
    def spiralOrder(self, matrix: list[list[int]]) -> list[int]:
       output= []
       row_begin, column_begin = 0,0
       row_end,column_end=len(matrix)-1,len(matrix[0])-1
       while(row_begin<= row_end and column_begin<=column_end):
        for j in range(column_begin,column_end+1):
            output.append(matrix[row_begin][j])
        row_begin +=1
        for i in range(row_begin,row_end+1):
            output.append(matrix[i][column_end])
        column_end -=1
        if(row_end>=row_begin):
         for j in range(column_end,column_begin-1,-1):
            output.append(matrix[row_end][j])
        row_end -=1
        if(column_end>column_begin):
         for i in range(row_end,row_begin-1,-1):
            output.append(matrix[i][column_begin])
        column_begin +=1
        
       return output


