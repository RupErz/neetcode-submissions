class Solution:
    def isPalindrome(self, s: str) -> bool:
        def isAlphaNum(char):
            if ((ord(char) >= ord('a') and ord(char) <= ord('z')) or (ord(char) >= ord('0') and ord(char) <= ord('9'))):
                return True 
            return False

        l, r = 0, len(s) - 1

        while l < len(s) and not isAlphaNum(s[l].lower()):
            l += 1
        while r > 0 and not isAlphaNum(s[r].lower()):
            r -= 1

        while l <= r:
            if s[l].lower() != s[r].lower():
                return False
            
            l += 1
            while l < len(s) and not isAlphaNum(s[l].lower()):
                l += 1
            r -= 1
            while r > 0 and not isAlphaNum(s[r].lower()):
                r -= 1
        
        return True 
    
        