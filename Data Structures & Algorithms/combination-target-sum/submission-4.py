class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        result = []
        def dfs(cur, curSum, curList):
            if curSum == target:
                result.append(curList.copy())
                return

            if curSum + nums[cur] <= target:
                curList.append(nums[cur])
                dfs(cur, curSum + nums[cur], curList)
                curList.pop()
            
            if cur + 1 < len(nums):
                dfs(cur + 1, curSum, curList)


        dfs(0, 0, [])
        return result 


