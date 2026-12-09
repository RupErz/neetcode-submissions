class Solution:
    def isValid(self, s: str) -> bool:
        matching = {
            "(": ")",
            "{": "}",
            "[": "]"
        }

        openBracket = []
        for b in s:
            if b in matching:
                openBracket.append(b)
            else:
                if len(openBracket) == 0 or matching[openBracket[-1]] != b:
                    return False
                openBracket.pop()
        
        return True if len(openBracket) == 0 else False
        
