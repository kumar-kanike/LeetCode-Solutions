# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        self.ans=-float('inf')

        def traversal(curr):
            self.ans
            if not curr:
                return 0
            maxLeft=max(0,traversal(curr.left))
            maxRight=max(0,traversal(curr.right))
            currMax=curr.val+maxLeft+maxRight
            self.ans=max(self.ans,currMax)

            return curr.val+max(maxLeft,maxRight)

        traversal(root)
        return self.ans        