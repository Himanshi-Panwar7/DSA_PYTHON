import collections
class TimeMap:

    def __init__(self):
      self.d_s= collections.defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.d_s[key].append((value,timestamp))
        
    def get(self, key: str, timestamp: int) -> str: 
       if key not in self.d_s:
         return ""
       enteries = self.d_s[key]
       if enteries[0][1]> timestamp:
        return ""                                  #when it comes to constraints thre you get the hint of binary search because it si telling All the timestamps timestamp of set are strictly increasing
       low ,high = 0, len(enteries)-1
       while low< high:
        mid = (low+high+1)//2
        if enteries[mid][1] <= timestamp:
            low= mid
        else:
            high = mid -1
       return enteries[low][0]

#also a trick to remeber
# Want the smallest valid answer? → Keep mid and push left (high = mid, round down).
# Want the largest valid answer? → Keep mid and push right (low = mid, round up)
