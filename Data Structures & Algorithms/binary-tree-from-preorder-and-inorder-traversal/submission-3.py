# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        n=len(preorder)
        self.idx=0
        start,end=0,n-1
        inorder_hash={elem:index for index,elem in enumerate(inorder)}

        def dfs(start,end):
            if start>end or self.idx>=n:
                return None
            root=TreeNode(preorder[self.idx])
            i=inorder_hash[preorder[self.idx]]
            self.idx+=1
            root.left=dfs(start,i-1)
            root.right=dfs(i+1,end)
            return root

        return dfs(start,end) 

        # if not preorder or not inorder:
        #     return None
        # root=TreeNode(preorder[0])

        # pos=inorder.index(preorder[0])

        # root.left=self.buildTree(preorder[1:pos+1],inorder[:pos])
        # root.right=self.buildTree(preorder[pos+1:],inorder[pos+1:])

        # return root
        

        