class Solution:
    def secondHighest(self, s: str) -> int:
        first = second = -1
        for ch in s:
            if ch.isdigit():
                val = int(ch)
                if val > first:
                    second, first = first, val
                elif first > val > second:
                    second = val
        return second
