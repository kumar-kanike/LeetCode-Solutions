# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        self.maxDiameter=0
        def find(curr):
            #nonlocal maxDiameter
            if not curr: return 0
            leftDepth=find(curr.left)
            rightDepth=find(curr.right)
            currDepth=leftDepth+rightDepth
            self.maxDiameter =max(currDepth,self.maxDiameter)
            return 1+max(leftDepth,rightDepth)


        find(root)
        return self.maxDiameter