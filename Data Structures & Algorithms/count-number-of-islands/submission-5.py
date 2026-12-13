class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        result = 0
        directions = [[0, 1], [0, -1], [1, 0], [-1, 0]]

        visited = set()
        def dfs(cr, cc):
            visited.add((cr, cc))
            grid[cr][cc] = "0"

            for dr, dc in directions:
                nr, nc = dr + cr, dc + cc
                if nr in range(ROWS) and nc in range(COLS) and (nr, nc) not in visited and grid[nr][nc] == "1":
                    dfs(nr, nc)

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == "1":
                    dfs(r, c) # Mark all neighbor spot to 0
                    result += 1
        
        return result 