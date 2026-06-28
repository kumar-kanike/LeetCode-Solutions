# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = righ
from collections import deque
class Solution:
    def postorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        if not root:
            return []
        ans=[]
        stack=[]
        curr=root
        last=set()
        #def peek():
         #   return stack[-1]
        while stack or curr:    
            while curr:
                stack.append(curr)
                curr=curr.left
            peeknode = stack[-1]
            if peeknode.right and peeknode.right not in last:
                curr=peeknode.right
            else:
                ans.append(peeknode.val)
                last.add(peeknode)
                stack.pop()
        return ans 
    