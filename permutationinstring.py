class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        k = len(s1)
        n = len(s2)
        if k > n:
            return False

        need = [0] * 26
        window = [0] * 26
        base = ord('a')

        for i in range(k):
            need[ord(s1[i]) - base] += 1
            window[ord(s2[i]) - base] += 1

        if window == need:
            return True

        # Slide window of size k across s2: add right char, drop left char
        for right in range(k, n):
            window[ord(s2[right]) - base] += 1
            window[ord(s2[right - k]) - base] -= 1
            if window == need:
                return True

        return False
        