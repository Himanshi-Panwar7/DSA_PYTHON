# class Solution:
#     def twoSum(self, numbers: list[int], target: int) -> list[int]:
#         sum=0
#         hashing=collections.defaultdict(int)
#         for  i, num in zip(range(1,len(numbers)+2),numbers): # but here it is follwing one based indexing 
#             sum = target-num
#             if sum in hashing:
#                 return [i,hashing[sum]] then here I dont have to return added one in both teh indices
#             hashing[sum]=i
#             target= sum # this was my intitution to revisise but the question make it easy buy alreading giving the num in incresing order
class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        left, right = 0, len(numbers)-1
        while left<right:
            current_sum = numbers[left]+ numbers[right]
            if current_sum == target:
                return [left+1, right+1]
            if current_sum<target:
                left +=1
            if current_sum>target:
                right -=1
        