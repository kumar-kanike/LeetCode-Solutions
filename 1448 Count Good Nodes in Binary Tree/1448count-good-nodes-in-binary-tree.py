# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        count=0
        def traversal(curr,max_val):
            nonlocal count
            print(curr.val)
            
            if curr.val>=max_val:
                count+=1
                print(curr.val)
            if curr.left:traversal(curr.left,max_val=max(max_val,curr.val))
            if curr.right: traversal(curr.right,max_val=max(max_val,curr.val))

        traversal(root,-float('inf'))
        return count