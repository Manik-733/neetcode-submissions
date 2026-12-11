class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:

        q = deque([])
        directions = [(0, -1), (-1, 0), (1, 0), (0, 1)]
        visited = set()

        lr = len(grid)
        lc = len(grid[0])
        dist = -1

        for r in range(lr):
            for c in range(lc):
                if grid[r][c] == 0:
                    q.append((r, c))
                    visited.add((r, c))

        while q:

            dist += 1
            for i in range(len(q)):

                r, c = q.popleft()
                
                grid[r][c] = dist

                for dr, dc in directions:
                    nr, nc = r + dr, c + dc

                    if not (nr < 0 or nc < 0 or nr >= lr or nc >= lc or grid[nr][nc] == -1 or (nr, nc) in visited):
                        q.append((nr, nc))
                        visited.add((nr, nc))
