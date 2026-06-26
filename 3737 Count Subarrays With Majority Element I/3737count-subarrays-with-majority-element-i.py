class Solution:
    def countMajoritySubarrays(self, nums: List[int], target: int) -> int:
        n = len(nums)

        s = 0
        offset = n
        less = 0
        ans = 0

        freq = [0] * (2 * n + 1)
        freq[offset] = 1  # s = 0

        for x in nums:
            if x == target:
                less += freq[s + offset]
                s += 1
            else:
                s -= 1
                less -= freq[s + offset]

            ans += less
            freq[s + offset] += 1

        return ans