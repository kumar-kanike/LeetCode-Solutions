from collections import defaultdict
class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        graph=defaultdict(list)
        for u,v in tickets:
            graph[u].append(v)
        for u in graph:
            graph[u].sort(reverse=True)
        res=[]

        def dfs(source):
            while graph[source]:
                next_dest=graph[source].pop()
                dfs(next_dest)
            res.append(source)
        dfs("JFK")
        return res[::-1]