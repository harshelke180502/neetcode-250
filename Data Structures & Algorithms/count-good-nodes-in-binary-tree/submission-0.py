# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        self.cnt=0
        def dfs(node,max_val):
            if not node:
                return 
            if node.val>=max_val:
                max_val=node.val
                self.cnt+=1
            left=dfs(node.left,max_val)
            right=dfs(node.right,max_val)
            
        dfs(root,root.val)
        return self.cnt


        
        