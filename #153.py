class Solution:
    def findMin(self, nums: list[int]) -> int:
        # I need to find the inflection point
        min_element= float('inf')
        low, high = 0 , len(nums)-1
        while low<high:
            mid = (low+high)//2
            if nums[mid]>nums[high]:   #this is the inflection point
                low= mid+1   # natirallu the element on the left shold be less than when compared to the element on the right but here when it is oppossite than it is case when the inflectionpoint is in between  and e assume that there is always a min element in [low, high] in last we are only left with the one element hich is naturally the minimum
            else:
                high = mid

        return nums[low]