class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:

        q = deque([])
        visited = set()
        directions = [(1, 0), (0, 1), (-1, 0), (0, -1)]
        fresh_fruit_counter = 0

        lr, lc = len(grid), len(grid[0])

        for r in range(lr):
            for c in range(lc):
                if grid[r][c] == 1:
                    fresh_fruit_counter +=1
                if grid[r][c] == 2:
                    q.append((r, c))
                    visited.add((r, c))
        
        if fresh_fruit_counter == 0:
            return 0

        minutes = -1

        while q:

            minutes += 1
            for _ in range(len(q)):

                r, c = q.popleft()

                for dr, dc in directions:
                    nr, nc = r + dr, c + dc

                    if not ( nr < 0 or nc < 0 or nr >= lr or nc >= lc or (nr, nc) in visited or grid[nr][nc] == 0):
                        q.append((nr, nc))
                        visited.add((nr, nc))
                        fresh_fruit_counter -=1
            

        if fresh_fruit_counter == 0:
            return minutes
        else:
            return -1
