# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:

        if not root:
            return []

        res = []

        q = deque([root])

    

        while q:

            flag = False
            for i in range(len(q)):
                
                node = q.popleft()
                print(f"for current node: {node.val} the flag is {flag}")
                
                if flag == False:
                    res.append(node.val)
                    flag = True

                if node.right:
                    q.append(node.right)
                if node.left:
                    q.append(node.left) 

        return res
            


        
        