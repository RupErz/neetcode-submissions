class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        result = []
        
        for i in range(len(nums)):
            curStart = nums[i]
            if curStart > 0:
                break
            if i - 1 >= 0:
                if curStart == nums[i - 1]:
                    continue

            if i + 1 < len(nums):
                l, r = i + 1, len(nums) - 1
                while l < r:
                    total = curStart + nums[l] + nums[r]
                    
                    if total < 0:
                        l += 1
                    elif total > 0:
                        r -= 1
                    else:
                        result.append([nums[i], nums[l], nums[r]])

                        l += 1
                        while l < len(nums) and nums[l] == nums[l - 1]:
                            l += 1
                        r -= 1
                        while r > i and nums[r] == nums[r + 1]:
                            r -= 1
        return result