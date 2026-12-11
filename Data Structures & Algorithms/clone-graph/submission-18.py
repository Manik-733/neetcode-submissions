"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:

        hm = {}

        def dfs(root):

            if not root:
                return
            
            if root in hm:
                return hm[root]

            clone = Node(val = root.val)
            hm[root] = clone

            for neighbor in root.neighbors:
                clone_neighbor = dfs(neighbor)
                clone.neighbors.append(clone_neighbor)

            return clone


        return dfs(node)
