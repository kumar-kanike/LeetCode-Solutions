class Solution:
    def countValidSubarrays(self, nums: list[int], x: int) -> int:
        n = len(nums)
        ans = 0

        for i in range(n):
            total = 0
            for j in range(i, n):
                total += nums[j]

                if total % 10 != x:
                    continue

                first = total
                while first >= 10:
                    first //= 10

                if first == x:
                    ans += 1

        return ans