class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        exist = set()
        for n in nums:
            exist.add(n)
        
        # because the list can be VERY long we need a way to reduce its input, by only consider filtering them .
        result = 0
        for n in nums:
            if n - 1 not in exist:
                length = 1
                cur = n + 1
                while cur in exist:
                    length += 1
                    cur += 1
                result = max(result, length)
        return result 
            
