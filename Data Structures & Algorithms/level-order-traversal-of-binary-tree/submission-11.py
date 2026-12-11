# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:

        if not root:
            return []

        q = deque([(root, 0)])
        res = []

        while q:

            node, level = q.popleft()
            
            # initialize new level in res if it doesn't exist 
            # bc without it we can't append value in empty index
            if level == len(res):
                res.append([])

            res[level].append(node.val)

            level +=1

            if node.left:
                q.append((node.left, level))
            if node.right:
                q.append((node.right, level))
        
        return res
