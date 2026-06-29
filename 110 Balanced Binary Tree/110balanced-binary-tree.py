# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        ans=[True]
        def traversal(node):
            if not node:
                return 0
            #if (leftDepth-rightDepth)>1 :
             
            #   ans[0]=False
            leftDepth=traversal(node.left)
            rightDepth=traversal(node.right)
            if abs(leftDepth-rightDepth)>1 :
                ans[0]=False             
            return 1+max(leftDepth,rightDepth)
        traversal(root)
        return ans[0]






        traversal(root)
