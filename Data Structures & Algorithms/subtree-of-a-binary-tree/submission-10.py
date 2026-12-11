# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:

        def dfs(root, subRoot):

            if not root:
                return False

            if root.val == subRoot.val:
                if isSameTree(root, subRoot):
                    return True
                    
            
            rr = dfs(root.right, subRoot)
            lr = dfs(root.left, subRoot)

            return rr or lr
        
        def isSameTree(root, subRoot):

            if not root and not subRoot:
                return True
            if not root or not subRoot:
                return False
            
            if root.val != subRoot.val:
                return False

            return isSameTree(root.right, subRoot.right) and isSameTree(root.left, subRoot.left)

        return dfs(root, subRoot)
