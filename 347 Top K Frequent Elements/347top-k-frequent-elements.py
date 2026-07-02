from queue import PriorityQueue
from typing import List

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # Step 1 – count frequencies
        freq = {}
        for num in nums:
            freq[num] = freq.get(num, 0) + 1

        # Step 2 – build a min‑heap (PriorityQueue)
        pq = PriorityQueue()
        for key, val in freq.items():
            pq.put((val, key))           # push (frequency, element)
            if pq.qsize() > k:           # keep only top k
                pq.get()                 # remove smallest frequency

        # Step 3 – extract elements
        ans = []
        while not pq.empty():
            _, element = pq.get()
            ans.append(element)

        return ans
