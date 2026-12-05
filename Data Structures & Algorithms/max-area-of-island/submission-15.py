class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:


        rows, cols = len(grid), len(grid[0])
        mxh = 0

        def dfs(r, c):

            if r < 0 or c < 0 or r >= rows or c >= cols or grid[r][c]==0:
                return 0

            grid[r][c] = 0

            h1 = dfs(r+1, c)
            h2 = dfs(r-1, c)
            h3 = dfs(r, c+1)
            h4 = dfs(r, c-1)

            h = h1 + h2 + h3 + h4

            return h + 1

            
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1:
                    res = dfs(r,c)

                    mxh = max(res, mxh)
                    print(mxh)

        return mxh




