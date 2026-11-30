def findMaxAverage(self, nums: list[int], k: int) -> float:
        # if len(nums)==k:
        #     return sum(nums)/k
        # current_max=nums[0]
        # current_sum =nums[0]
        # final_sum=nums[0]
        # count=0
        # for j in range(1,len(nums)):    # here I applied kadane algorith but it is valid when we want the maximum 
                                              # sum can be produced by any number of element but when it is fixed size I need to use sliding window to get teh sum by the number of elemnt given in q
        #  if count!=k:
        #   if current_max + nums[j] >nums[j]:
        #     count+=1
        #     current_sum=max(current_max + nums[j] ,nums[j])
        #   else:
        #     count=0
        #   final_sum = max(current_sum,final_sum)
        # return final_sum/k
        
        # 1. Sum of the very first window of size k
        window_sum = sum(nums[:k])
        max_sum = window_sum

        # 2. Slide the window from index k to the end
        for i in range(k, len(nums)):
            window_sum += nums[i] - nums[i - k]
            max_sum = max(max_sum, window_sum)

        return max_sum / k