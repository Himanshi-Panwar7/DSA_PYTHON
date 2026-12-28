from math import inf
class Solution:
    def findMedianSortedArrays(self, nums1: list[int], nums2: list[int]) -> float:
       #this is the binary search algoritm so it runs on logn therefore we will choose the smaller array so that we can minimze the indexes to traverse on so nums1 will be the smaller array

       # our goal in this problem is to decide the left and right of the final array whose mid we need to find

       if len(nums1)> len(nums2):
        nums1, nums2 = nums2, nums1
       n1,n2 = len(nums1),len(nums2)
       total = n1+n2
       half= (total+1)//2 
       low , high = 0 , len(nums1)               
       while low <= high:
        i = (low+ high)//2 # this is the mid of nums1 before which I need to take for the left part of my final array
        j= half-i          # this is the mid of the nums2 before which I need to take to form the left half of my final array
        #now allocating for the comparison
        left1 = nums1[i-1] if i>0 else -inf
        right1 = nums1[i] if i< n1 else inf
        left2 = nums2[j-1] if j>0 else -inf
        right2 = nums2[j] if j< n2 else inf

        # now updating the pointer
        if (left1 <=right2) and (left2 <=right1):
            if total %2 ==1:
             return max(left1, left2)
            return (max(left1, left2) + min(right1,right2))/2
        elif left1 > right2:   # took too many elements from num1
            high = i -1 
        else:                  #took less elements from nums1
            low = i +1