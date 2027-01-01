class Solution:
    def findKthPositive(self, arr: list[int], k: int) -> int:
        # this is the brute force approach
        if k< arr[0]:
            return k
        n= len(arr)
        for i in range(n):
            if arr[i]<=k:
                k +=1
            else:
                break
        return k


class Solution:
    def findKthPositive(self, arr: list[int], k: int) -> int:
        # this is the optimal approach
        n= len(arr)
        low , high = 0, n-1
        while low<= high:
            mid = (low+high)//2
            missing = arr[mid]-(mid+1)
            if missing < k:
                low = mid+1
            else:
                high = mid -1
        return low+k #or high+1+k