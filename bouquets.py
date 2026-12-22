class Solution:
    def minDays(self, bloomDay: list[int], m: int, k: int) -> int:
        if len(bloomDay) < m*k:
            return -1
    
        low,high = min(bloomDay), max(bloomDay)
        while low< high:
            mid = (low+high)//2  #if we wait mid no of days , will we able to make m bouquets with k        adjacent flower
            bouquets=0
            flowers=0
            for days in bloomDay:
                if days <= mid:
                    flowers +=1
                    if flowers==k:
                        bouquets +=1
                        flowers=0
                else:
                    flowers=0
            
            if bouquets <m:
                low= mid+1
            else:
                high= mid
        return low