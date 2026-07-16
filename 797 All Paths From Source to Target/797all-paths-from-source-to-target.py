import time
class Solution:
    def allPathsSourceTarget(self, graph: List[List[int]]) -> List[List[int]]:
        self.n=len(graph)
        
        print(self.n)
        res=[]
        def dfs(source,path):
            if source == self.n-1:
                res.append(path[:])
                return 
            for node in graph[source]:
                path.append(node)
                dfs(node,path)
                path.pop()
        dfs(0,[0])
        return res