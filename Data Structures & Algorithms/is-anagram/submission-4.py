class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        freqA = [0] * 26
        freqB = [0] * 26

        for n in s:
            freqA[ord(n) - ord('a')] += 1
        for n in t:
            freqB[ord(n) - ord('a')] += 1
        
        return freqA == freqB