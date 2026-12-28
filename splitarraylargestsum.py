class Solution:
    def splitArray(self, nums: list[int], k: int) -> int:
        total = sum(nums)
        if k ==1:
            return total
        max_element = max(nums)
        low,high = max(max_element, (total +k-1)//k),total

        while low < high:
            mid = (low+high)//2
            split =1
            r_sum =0
            for num in nums:
                if r_sum + num > mid:
                    split +=1
                    r_sum = num
                    if split>k:
                        break
                else:
                    r_sum +=num
            if split> k:
                low= mid+1
            else:
                high = mid
        return low
