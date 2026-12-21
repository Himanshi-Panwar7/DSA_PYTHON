class Solution:
    def mySqrt(self, x: int) -> int:
        #this is the binary search method
        if x<2:
            return x
        low, high = 1, x//2
        while low <= high:
            mid = (low+high)//2
            sq_rt= mid*mid
            if sq_rt==x:
                return mid
            elif sq_rt<x:
                low = mid+1
            else:
                high = mid-1
        return high # or you can return low-1


        #Now the newton method
        if x<2:
            return x
        r= x
        while r*r> x:
            r=(r+x//r)//2
        return r
#    Suppose we want $\sqrt{20}$, and we start with a guess that is too big, say r = 10.

# Ask: what number times 10 equals 20? That's 20 / 10 = 2.
# Because 10 is too big (above $\sqrt{20} \approx 4.47$), its partner 2 must be too small (below $4.47$).
# So the true $\sqrt{20}$ is trapped strictly between 10 and 2.
# Take their average: (10 + 2) / 2 = 6. Now 6 is dramatically closer to 4.47 than 10 was!
# Repeat with 6: its partner is 20 // 6 = 3. Average them: (6 + 3) // 2 = 4. Done—4 * 4 = 16 <= 20