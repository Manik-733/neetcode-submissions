class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:

        output = []
        adj = [[] for i in range(numCourses)]

        for a, b in prerequisites:
            adj[b].append(a)

        visited = set()
        visiting = set()

        def dfs(root):
            nonlocal output
            if root in visiting:
                output = []
                return False

            if root in visited:
                return True
            
            visiting.add(root)
            visited.add(root)

            for n in adj[root]:
                if dfs(n) == False:
                    return False

            output.append(root)            
            visiting.remove(root)
            return True

        
        for n in range(numCourses):
                if not dfs(n):
                    return []

        return output[::-1]
