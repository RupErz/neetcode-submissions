class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        result = {}
        for s in strs:
            item = [0] * 26
            for c in s:
                item[ord(c) - ord('a')] += 1
            
            if tuple(item) not in result:
                result[tuple(item)] = []
            result[tuple(item)].append(s)
        

        return [v for v in result.values()]
