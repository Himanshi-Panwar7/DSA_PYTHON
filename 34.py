class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
     def findbound(is_first:bool)->int:
       low,high = 0, len(nums)-1
       bound=-1
       while low<= high:
            mid = (high+low)//2
            if nums[mid]==target:
                bound= mid
                if is_first:
                    high=mid-1 # search in left
                else:
                    low= mid+1 # search in right
            elif nums[mid]> target:
                high=mid-1
            else:
                low= mid+1
       return bound


     first_bound=findbound(True)
     if first_bound == -1:
        return[-1,-1]
     second_bound= findbound(False)
     return [first_bound,second_bound]