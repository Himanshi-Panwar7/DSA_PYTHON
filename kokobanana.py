import math
class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        if len(piles)==h:  # It means that koko need to finish 1 pile per hour and the speed is masx in that list
          return max(piles)
        low, high=1,max(piles)
        while low<high:
            mid =(low+high)//2
            hr=0
            for x in piles:
                hr += math.ceil(x/mid)
            if hr<=h:
                high = mid
            else:
                low=mid+1
        return low