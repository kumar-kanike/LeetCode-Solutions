from collections import defaultdict
from collections import deque
class Solution:
    def validPath(self, n: int, edges: list[list[int]], source: int, destination: int) -> bool:
        graph=defaultdict(list)
        for u,v in edges:
            graph[u].append(v)
            graph[v].append(u)
        visited=set()
        def dfs(source):
            visited.add(source)
            if source==destination:
                return True
            for n in graph[source]:
                if n not in visited:
                    if dfs(n):
                        return True
            return False
        return dfs(source)
                     

