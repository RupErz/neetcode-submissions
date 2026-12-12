class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        # directions = [[1, 0], [0, 1]]

        # memo = {}
        # def dfs(cr, cc):
        #     if cr == m - 1 and cc == n - 1:
        #         return 1
        #     if (cr, cc) in memo:
        #         return memo[(cr, cc)]
            
        #     total = 0
        #     for dr, dc in directions:
        #         if dr + cr < m and dc + cc < n:
        #             total += dfs(dr + cr, dc + cc)
            
        #     memo[(cr, cc)] = total
        #     return total 
        
        # return dfs(0, 0)

        bottom = [1] * n

        for i in range(m - 2, -1, -1):
            dp = [0] * n
            dp[-1] = 1

            for j in range(n - 2, -1, -1):
                dp[j] = bottom[j] + dp[j + 1]
            bottom = dp
        
        return bottom[0]
