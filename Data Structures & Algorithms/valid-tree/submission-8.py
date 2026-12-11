class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:

        # tree is valid if:
        # 1. every node is connected ( has an edge to another node )
        # 2. does not have cycles

        adjList= {i: [] for i in range(n)}

        for u, v in edges:
            adjList[u].append(v)
            adjList[v].append(u)
        
        visited = set()

        def dfs(node, parent):

            if node in visited:
                return False

            visited.add(node) 

            for n in adjList[node]:

                # we dont wanna go back to previous node ( eliminate false positive )
                # since when we dfs we visit every single neighbor node
                # we only wanna return False when we detect cycle
                if n == parent:
                    continue
                if not dfs(n, node):
                    return False
            
            return True
        
        # we check length to make sure every node is connected
        return dfs(0, -1) and len(visited) == n
