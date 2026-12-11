class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:

        adj = [[] for _ in range(n)]
        
        for a, b in edges:
            adj[a].append(b)
            adj[b].append(a)
        
        visited = set()

        def dfs(root, parent):

            if root in visited:
                return False

            visited.add(root)

            for n in adj[root]:

                if n == parent:
                    continue

                if not dfs(n, root):
                    return False
                
            return True

        return dfs(0, -1) and n == len(visited)
