class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        cur = 1
        onward = [1] * len(nums)
        for i in range(len(nums)):
            onward[i] = nums[i] * cur
            cur *= nums[i]
        
        back = 1
        backward = [1] * len(nums)
        for i in range(len(nums) - 1, -1, -1):
            backward[i] = nums[i] * back
            back *= nums[i]
        
        result = [1] * len(nums)
        for i in range(len(nums)):
            left = onward[i - 1] if i - 1 >= 0 else 1
            right = backward[i + 1] if i + 1 < len(nums) else 1
            result[i] = left * right
        
        return result 
