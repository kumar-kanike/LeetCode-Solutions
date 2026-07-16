class Solution:
    def validPath(self, n: int, edges: List[List[int]], source: int, destination: int) -> bool:
        if source == destination:
            return True

        graph = defaultdict(list)
        for a, b in edges:
            graph[a].append(b)
            graph[b].append(a)

        visited = [False] * n
        q = deque([source])
        visited[source] = True

        while q:
            cur = q.popleft()
            if cur == destination:
                return True
            for nei in graph[cur]:
                if not visited[nei]:
                    visited[nei] = True
                    q.append(nei)
        return False