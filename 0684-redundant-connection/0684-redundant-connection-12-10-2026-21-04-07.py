from collections import defaultdict

class Solution:
    def findRedundantConnection(self, edges):

        graph = defaultdict(list)

        def dfs(curr, target, visited):
            if curr == target:
                return True

            visited.add(curr)

            for neighbor in graph[curr]:
                if neighbor not in visited:
                    if dfs(neighbor, target, visited):
                        return True

            return False

        for u, v in edges:

            visited = set()

            if dfs(u, v, visited):
                return [u, v]

            graph[u].append(v)
            graph[v].append(u)