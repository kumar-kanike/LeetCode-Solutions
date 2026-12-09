from collections import defaultdict
class Solution:
    def findItinerary(self, tickets: list[list[str]]) -> list[str]:
        graph=defaultdict(list)
        for u,v in tickets:
            graph[u].append(v)
        for u in graph:
            graph[u].sort()
        print(graph)
        visit=[]
        def bfs(start, visit):
            while graph[start]:
                s=graph[start].pop(0)
                bfs(s,visit)
            visit.append(start)

        bfs('JFK', visit)

        return visit[::-1]