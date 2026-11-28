# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        n=0
        stack=[root]
        cur=root
        while cur or stack:
            while cur:
                stack.append(cur)
                cur=cur.left

            cur=stack.pop()
            n+=1
            if n==k:
                return cur.val
            cur=cur.right
        

        # self.res=0
        # def dfs(node,cnt):
        #     if not node:
        #         return cnt
            
        #     left=dfs(node.left,cnt)
        #     cnt=left+1
        #     if cnt==k:
        #         self.res=node.val
        #         return cnt
        #     right=dfs(node.right,cnt)
        #     return right
        
        # dfs(root,0)
        # return self.res
        