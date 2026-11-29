class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        nums.sort()
        output=[]
        for i in range(0,len(nums)-2):
            j= i+1
            k= len(nums)-1
            while j<k:
                sum= nums[i]+nums[j]+nums[k]
                if sum==0:
                    output.append([nums[i],nums[j],nums[k]])
                    j+=1
                    k-=1
                elif sum<0:
                    j+=1
                else:
                    k-=1

        output = [list(t) for t in set(tuple(x)for x in output)]
        return output