class Solution:
    def findAnagrams(self, s: str, p: str) -> list[int]:
        n, k= len(s), len(p)
        if n<k:
            return []
        result=[]
        p_count =[0]*26
        window_count=[0]*26
        for i in range(k):
            p_count[ord(p[i])-ord('a')] +=1
            window_count[ord(s[i])-ord('a')] +=1
        if p_count== window_count:
            result.append(0)
        for right in range(k,n):
            window_count[ord(s[right])-ord('a')] +=1
            window_count[ord(s[right-k])-ord('a')] -=1
            if p_count == window_count:
                result.append(right-k+1)
        return result