class Solution:
    def makeConnected(self, n: int, connections: List[List[int]]) -> int:
        if len(connections)<n-1:
            return -1
        visited=[False]*n
        graph = [[] for _ in range(n)]
        print(graph)
        for u,v in connections:
            graph[u].append(v)
            graph[v].append(u)

        def bfs(source,visited):
            q=[source]
            visited[source]=True
            while q:
                curr=q.pop(0)
                for neighbor in graph[curr]:
                    if not visited[neighbor]:
                        visited[neighbor]=True
                        q.append(neighbor)


        connected=0
        for i in range(n):
            if not visited[i]:
                bfs(i,visited)
                connected+=1
        print(connected)
        return connected-1

        