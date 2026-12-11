# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:

        count = 0

        def dfs(root, maxDepth):
            nonlocal count
            if not root:
                return 
            
            if root.val >= maxDepth:
                count +=1
            
            maxDepth = max(root.val, maxDepth)

            dfs(root.left, maxDepth)
            dfs(root.right, maxDepth)
        
        dfs(root, float("-inf"))
        return count
