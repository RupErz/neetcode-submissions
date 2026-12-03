class Solution:

    def encode(self, strs: List[str]) -> str:
        # 5Hello5World
        # 5 H e l l o
        # 0 1 2 3 4 5
        encoded = ""
        for s in strs:
            encoded += str(len(s)) + "$" + s # Need a delimiter in case len > 9
        return encoded

    def decode(self, s: str) -> List[str]:
        result = []

        idx = 0
        while idx < len(s):
            # Get the number
            num = ""
            while idx < len(s) and s[idx] != "$":
                num += s[idx]
                idx += 1
            
            # Ptr currently at delimiter
            toAdd = s[idx + 1 : idx + int(num) + 1]
            idx = idx + int(num) + 1
            
            result.append(toAdd)
            
        return result 

