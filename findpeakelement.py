class Solution:
    def findPeakElement(self, nums: list[int]) -> int:
        low , high = 0, len(nums)-1
        while low < high:
           mid = (low+high)//2 
           if nums[mid]<nums[mid+1]:               
             low = mid +1
           else:
            high= mid
        return low 
         # the key idea i sthat there is always a peak element in [low,high] so whwn we keep on
                                                    # shrinking ultimately there will the time when low == high and our preassumption tell that tere is akways an peak element between low and high therefor the peak elemnet is itself low or high       