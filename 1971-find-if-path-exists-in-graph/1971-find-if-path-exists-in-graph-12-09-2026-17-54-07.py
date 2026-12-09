from collections import defaultdict
from collections import deque
class Solution:
    def validPath(self, n: int, edges: list[list[int]], source: int, destination: int) -> bool:
        if source==destination:
            return True
        if len(edges)==0:
            return False
        graph=defaultdict(list)

        for each in edges:
            graph[each[0]].append(each[1])
            graph[each[1]].append(each[0])
            
        print(graph)
        
        visited=set()
        q=deque([source])
        print("q:",q)

        while q:
            curr=q.popleft()
            visited.add(curr)
            for n in graph[curr]:
                if n not in visited:
                    q.append(n)
                    visited.add(n)
                if n==destination:
                    return True
        
        return False



