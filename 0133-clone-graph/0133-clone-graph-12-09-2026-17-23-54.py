"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""
from collections import deque
from typing import Optional
class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return 
        stack=[node]
        cloneRoot=Node(node.val)
        visited={}
        visited[node]=cloneRoot
        while stack:
            curr=stack.pop()
            
            for n in curr.neighbors:
                if n not in visited:
                    visited[n]=Node(n.val)
                    stack.append(n)
                
                cloneCurr=visited[curr]
                cloneCurr.neighbors.append(visited[n])
        return cloneRoot


