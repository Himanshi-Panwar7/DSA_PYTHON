class Solution:
    def maxDistance(self, position: list[int], m: int) -> int:
        # we need to get largest minimum magnetic force in all previous problwm we were finding minimum of maximum but here we are with min of maximum
        position.sort()
        low, high = 1,(position[-1]-position[0])//(m-1) # because for m balls there are m-1 even spaces
          
        while low< high:
            mid = (low+high+1)//2 #whenever you pair low = mid pay attention to round up
            balls=1
            last_pos=position[0]
            for pos in position[1:]:
                if pos- last_pos >= mid:
                    balls +=1
                    last_pos=pos
                    if balls>m:
                        break
            if balls >= m:             #this is the new pattern to get minimum of maximum
                low = mid
            else:
                high = mid-1       

        return low