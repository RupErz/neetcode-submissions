class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        directions = [[1, 0], [0, 1]]

        memo = {}
        def dfs(cr, cc):
            if cr == m - 1 and cc == n - 1:
                return 1
            if (cr, cc) in memo:
                return memo[(cr, cc)]
            
            total = 0
            for dr, dc in directions:
                if dr + cr < m and dc + cc < n:
                    total += dfs(dr + cr, dc + cc)
            
            memo[(cr, cc)] = total
            return total 
        
        return dfs(0, 0)

