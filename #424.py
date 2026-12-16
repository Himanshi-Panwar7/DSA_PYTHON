class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        left = 0
        rval=0
        chardict={}
        max_freq =0
        for right,char in enumerate(s):
            chardict[char] = chardict.get(char,0)+1
            max_freq = max(max_freq,chardict[char])
            if (right- left+1)- max_freq >k:
                chardict[s[left]] -=1
                left +=1
            rval = max(rval, right-left+1)
        return rval