class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        result = float("inf")
        memo = {}
        
        def dfs(i, total):
            if total > amount:
                return float("inf")
            if total == amount:
                return 0
            if (i, total) in memo:
                return memo[(i, total)]
            
            result = 1 + dfs(i, total + coins[i])
            if i + 1 < len(coins):
                result = min(result, dfs(i + 1, total))
            
            memo[(i, total)] = result
            
            return result
        r = dfs(0, 0)
        return r if r != float("inf") else -1
        
            