class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:

        output = []

        def cycle_detection(new_edges):

            adj = [[] for _ in range(len(new_edges) + 1)]
            visited = set()
            
            for a, b in new_edges:
                adj[a - 1].append(b - 1)
                adj[b - 1].append(a - 1)
            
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


            return dfs(0, -1) and len(visited) == len(new_edges) + 1
            
        for e in edges:
            new_edges = edges.copy()
            new_edges.remove(e)
            if cycle_detection(new_edges):
                output.append(e)
        
        return output[-1]
