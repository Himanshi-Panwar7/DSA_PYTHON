class Solution:
    def minWindow(self, s: str, t: str) -> str:
        window = {}
        t_dict={}
        left=0
        result= [-1,-1]
        result_len = float("inf")
        have =0
        for i, val in enumerate(t):
            t_dict[val]= t_dict.get(val,0)+1
        need = len(t_dict)

        for right, char in enumerate(s):
            window[char]= window.get(char,0)+1
            if char in t_dict and window[char]==t_dict[char]:
                have +=1
            while have == need:
                if right-left+1 < result_len:
                    result=[left, right]
                    result_len = right-left+1
                left_char = s[left]
                window[left_char] -=1
                if left_char in t_dict and window[left_char]<t_dict[left_char]:
                    have -=1
                left +=1

        l,r = result
        return s[l:r+1] if result_len != float("inf") else ""

                
                

