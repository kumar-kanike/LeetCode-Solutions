# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = leftns
#         self.right = right
from collections import deque
class Solution:
    def zigzagLevelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        d=deque([root])
        if not root :
            return []
        level1=0
        ans=[]
        while d:
            curr_list=deque()
            level=len(d)
            for _ in range(level):
                curr=d.popleft()
                if level1%2==0:
                    curr_list.append(curr.val)
                else:
                    curr_list.appendleft(curr.val)
                if curr.left: d.append(curr.left)
                if curr.right: d.append(curr.right)
            ans.append(list(curr_list))
            level1 +=1
        return ans          

    