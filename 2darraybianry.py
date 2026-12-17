class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        low, high = 0,len(matrix)-1
        while low<=high:
            mid = (low+high)//2
            if matrix[mid][0]==target or matrix[mid][-1]== target:
                return True
            elif matrix[mid][-1]< target:
                low = mid+1
            elif matrix[mid][0]>target:
                high= mid-1
            else:
             r_low, r_high=0,len(matrix[mid])-1
             while r_low<= r_high:
                r_mid=(r_low+ r_high)//2
                if matrix[mid][r_mid]==target:
                    return True
                elif matrix[mid][r_mid]>target:
                    r_high=r_mid-1
                else:
                    r_low= r_mid+1
            
             return False
        return False


        #kudos to you himanshi you wrote this approach on your own without any gpt help and this is the most intutuive approach keep it up
