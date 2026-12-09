from collections import deque
class Solution:
    def allPathsSourceTarget(self, graph: list[list[int]]) -> list[list[int]]:

        destination=len(graph)-1
        res=[]
        def bfs(source,ans,visited):
            visited.append(source)
            ans.append(source)
            if source==destination:
                res.append(ans[:])
                return 

            for n in graph[source]:
                if n not in visited:
                    bfs(n,ans,visited)
                    visited.pop()
                    ans.pop()

        bfs(0,[],[])
        return res


        
