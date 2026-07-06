class Solution:
    def eraseOverlapIntervals(self, arr: List[List[int]]) -> int:
        if not arr:
            return 0
        arr.sort(key=lambda x: x[1])
        removeCount = 0
        k = float('-inf')
        for start, end in arr:
            if start < k:
                removeCount += 1
            else:
                k = end
        return removeCount