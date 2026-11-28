# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:

        #bfs
        res=0
        q=deque()
        q.append((root,-float("inf")))

        while q:
            node,maxval=q.popleft()
            if node.val>=maxval:
                res+=1
            if node.left:
                q.append((node.left,max(maxval,node.val)))
            if node.right:
                q.append((node.right,max(maxval,node.val)))

        return res


            

        #recursive dfs
        # self.cnt=0
        # def dfs(node,max_val):
        #     if not node:
        #         return 
        #     if node.val>=max_val:
        #         max_val=node.val
        #         self.cnt+=1
        #     left=dfs(node.left,max_val)
        #     right=dfs(node.right,max_val)
            
        # dfs(root,root.val)
        # return self.cnt


        
        