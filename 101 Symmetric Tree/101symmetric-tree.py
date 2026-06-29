# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def isSymmetric(self, root: Optional[TreeNode]) -> bool:
        q=deque()
        if not root:
            return False
        q.append(root.left)
        q.append(root.right)
        while q:
            p1=q.popleft()
            p2=q.popleft()
            if not p1 and not p2: continue
            if not p1 or not p2:  return False
            if p1.val != p2.val : return False
            q.append(p1.left)
            q.append(p2.right)
            q.append(p1.right)
            q.append(p2.left)
        return True
        