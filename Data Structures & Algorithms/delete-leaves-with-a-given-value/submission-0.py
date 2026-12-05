# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def removeLeafNodes(self, root: Optional[TreeNode], target: int) -> Optional[TreeNode]:
        if not root:
            return None

        left=self.removeLeafNodes(root.left,target)
        root.left=left
        right=self.removeLeafNodes(root.right,target)
        root.right=right

        if target==root.val and not root.left and not root.right:
            # print(root.val,root.left,root.right)
            return None


        # root=self.removeLeafNodes(root,target)
        return root
        