class Solution:
    def solve(self, board: List[List[str]]) -> None:

        lr, lc = len(board), len(board[0])

        def dfs(r, c):
            print("running?")
            if r < 0 or c < 0 or r >= lr or c >= lc or board[r][c] == 'X' or board[r][c] == 'Z':
                return
                
            board[r][c] = 'Z'
            dfs(r + 1, c)
            dfs(r - 1, c)
            dfs(r, c + 1)
            dfs(r, c - 1)

        # Os that are on the edge
        for r in range(lr):
            for c in range(lc):
                if board[r][c] == 'O':
                    if (r == 0 or c == 0 or c == (lc - 1) or r == (lr - 1)):
                        dfs(r, c)

        # Os that are in the middle
        for r in range(lr):
            for c in range(lc):
                if board[r][c] == 'O':
                        board[r][c] = 'X'
        
        for r in range(lr):
            for c in range(lc):
                if board[r][c] == 'Z':
                        board[r][c] = 'O'
