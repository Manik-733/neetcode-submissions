class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:

        res = 0

        lr = len(grid)
        lc = len(grid[0])

        def dfs(r, c):

            if r < 0 or c < 0 or r >= lr or c >= lc or grid[r][c] == 0:
                return 0 
            
            grid[r][c] = 0
            score1 = dfs(r + 1, c)
            score2 = dfs(r - 1, c)
            score3 = dfs(r, c + 1)
            score4 = dfs(r, c - 1)

            return 1 + (score1 + score2 + score3 + score4)

        
        for r in range(lr):
            for c in range(lc):
                if grid[r][c] == 1:
                    val = dfs(r, c)
                    res = max(res, val)
        
        return res
