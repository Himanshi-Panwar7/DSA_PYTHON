class Solution:
    def shipWithinDays(self, weights: list[int], days: int) -> int:
        total = sum(weights)
        max_weight= max(weights)
        if days==1:
            return total
        if days>=len(weights):
            return max_weight
        
        low , high = max(max_weight,(total+days-1)//days), total
        while low <high:
            mid= (low+high)//2   # if we ship mid amount of weight per day will it take days amount of days
            r_days =1
            sum_weight=0
            for weight in weights:
                if sum_weight+weight > mid:
                    r_days +=1
                    sum_weight = weight
                else:
                    sum_weight += weight
            if r_days <= days:
                high = mid
            else:
                low= mid+1
         
        return low