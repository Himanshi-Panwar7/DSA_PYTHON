class Solution:
    def singleNonDuplicate(self, nums: list[int]) -> int:
       low,high = 0, len(nums)-1
       while low <high:
        mid= (low+high)//2
        if mid%2 == 1:
            mid -=1
        if nums[mid]==nums[mid+1]:
            low = mid+2
        else:
            high= mid
       return nums[low] # unique element will exist whwre there is low = high