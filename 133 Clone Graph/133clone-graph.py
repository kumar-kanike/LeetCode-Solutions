"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

from typing import Optional
class Solution:
    def cloneGraph(self, root: Optional['Node']) -> Optional['Node']:
        if not root:
            return None 

        q=[root]
        visited={}

        cloneroot=Node(root.val)        
        visited[root]=cloneroot
        while q:
            curr=q.pop(-1)
            
            for n in  curr.neighbors:
                if n not in visited:
                    visited[n]=Node(n.val)
                    q.append(n)
                clone=visited[curr]
                clone.neighbors.append(visited[n])
        return cloneroot