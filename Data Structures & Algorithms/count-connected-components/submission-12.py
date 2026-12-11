class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:

        adj = [[] for i in range(n)]

        for a, b in edges:
            adj[a].append(b)
            adj[b].append(a)

        visited = set()
        output = 0

        def dfs(root):

            if root in visited:
                return
            
            visited.add(root)

            for n in adj[root]:
                dfs(n)

        for i in range(n):
            if i not in visited:
                dfs(i)
                output +=1

        return output
