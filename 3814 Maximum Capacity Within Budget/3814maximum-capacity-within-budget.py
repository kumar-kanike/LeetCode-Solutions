class Solution:
    def maxCapacity(self, costs: list[int], capacity: list[int], budget: int) -> int:
        n = len(costs)
        machines = [[0, 0] for _ in range(n)]

        for i in range(n):
            machines[i][0] = costs[i]
            machines[i][1] = capacity[i]

        machines.sort(key=lambda a: a[0])

        prefixMax = [0] * n
        prefixMax[0] = machines[0][1]
        for i in range(1, n):
            prefixMax[i] = max(prefixMax[i - 1], machines[i][1])

        ans = 0

        for i in range(n):
            cost1 = machines[i][0]
            cap1 = machines[i][1]

            if cost1 < budget:
                ans = max(ans, cap1)

            remaining = budget - cost1 - 1
            if remaining <= 0:
                continue

            l, r = 0, i - 1
            idx = -1
            while l <= r:
                mid = (l + r) // 2
                if machines[mid][0] <= remaining:
                    idx = mid
                    l = mid + 1
                else:
                    r = mid - 1

            if idx != -1:
                ans = max(ans, cap1 + prefixMax[idx])

        return ans