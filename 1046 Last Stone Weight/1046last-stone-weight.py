import heapq
class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        nums=[-x for x in stones]
        heapq.heapify(nums)
        while len(nums)>1:
            largest = -heapq.heappop(nums)
            smallest= -heapq.heappop(nums)
            print(largest,smallest)
            if largest==smallest:
                continue
            else:
                val=largest-smallest
                heapq.heappush(nums,-val)
        return -nums[0] if nums else 0
        