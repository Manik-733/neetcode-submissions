class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:

        adj = [[] for _ in range(numCourses)]
        visited = set()
        visiting = []

        for a, b in prerequisites:
            adj[b].append(a)

        def dfs(root): 
            
            if root in visiting:
                return False

            if root in visited:
                return True
            
            visited.add(root)
            visiting.append(root)

            for n in adj[root]:
                if dfs(n) == False:
                    return False
            
            visiting.remove(root)
            
            return True
        
        for n in range(numCourses):
            if dfs(n) == False:
                    return False
        
        return True
