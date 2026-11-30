class Solution:
    def sortColors(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        #we will divide the array in four regionswhereeverything to th eleft of low is 0 low to mid contain 1mid to
        #1 and then mid to high conatin unprocessed
        low, mid, high= 0,0,len(nums)-1
        while(mid<=high):
            if nums[mid]==0:
                nums[low],nums[mid]= nums[mid],nums[low]
                low +=1
                mid+=1
            elif nums[mid]==1:
                mid +=1
            else:
                nums[mid],nums[high]= nums[high],nums[mid]
                high -=1