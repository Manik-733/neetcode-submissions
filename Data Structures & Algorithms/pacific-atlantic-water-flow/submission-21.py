class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:

        lr, lc = len(heights), len(heights[0])
        res = []

        pac = set()
        atl = set()

        def dfs(r, c, height, flag):

            if r < 0 or c < 0 or r >= lr or c >= lc or height > heights[r][c]:
                return
            
            if flag == 'pac':
                if (r, c) in pac:
                    return
                pac.add((r, c))
            
            if flag == 'atl':
                if (r, c) in atl:
                    return
                atl.add((r, c))
            
            dfs(r + 1, c, heights[r][c], flag)
            dfs(r - 1, c, heights[r][c], flag)
            dfs(r, c + 1, heights[r][c], flag)
            dfs(r, c - 1,heights[r][c], flag)

        for r in range(lr):
            for c in range(lc):
                if r == 0 or c == 0:
                    dfs(r, c, 0, 'pac')
                if r == lr - 1 or c == lc - 1:
                    dfs(r, c, 0, 'atl')
        
        for p in pac:
            if p in atl:
                res.append(p)
        
        return res
