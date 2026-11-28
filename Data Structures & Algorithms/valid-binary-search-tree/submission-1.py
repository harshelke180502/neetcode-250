# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        q=deque()
        q.append([root,float("-inf"),float("inf")])

        while q:
            node,min_val,max_val=q.popleft()

            if not node:
                continue

            if not(min_val<node.val<max_val):
                return False
           
            q.append((node.left,min_val,node.val))
            q.append((node.right,node.val,max_val)) 
        
        return True



        