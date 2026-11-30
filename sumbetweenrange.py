# class NumArray: this is my method but it take logn

#     def __init__(self, nums: list[int]):
#         self.nums= nums

#     def sumRange(self, left: int, right: int) -> int:
#         total = 0
#         for i in range(left,right+1):
#           total+= self.nums[i]
#         return total
class NumArray:

    def __init__(self, nums: list[int]):
        self.nums= nums
        self.prefix=[0]
        for num in nums:
            self.prefix.append(self.prefix[-1]+num)
    def sumRange(self, left: int, right: int) -> int:
        return self.prefix[right+1]-self.prefix[left]
       
    
