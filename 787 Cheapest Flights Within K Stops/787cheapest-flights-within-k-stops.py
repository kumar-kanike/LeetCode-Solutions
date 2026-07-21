class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        graph = [[] for _ in range(n)]
        for u, v, price in flights:
             graph[u].append((v, price))

        minPrice = [float('inf')] * n
        minPrice[src] = 0

        q = deque([(src, 0, 0)])  # city, cost, stops

        while q:
            city, cost, stops = q.popleft()
            if stops > k:
                continue

            for nxt, price in graph[city]:
                newPrice = cost + price
                if newPrice < minPrice[nxt]:
                    minPrice[nxt] = newPrice
                    q.append((nxt, newPrice, stops + 1))
        return -1 if minPrice[dst] == float('inf') else minPrice[dst]