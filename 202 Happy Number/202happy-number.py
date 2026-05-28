class Solution:
    def isHappy(self, n: int) -> bool:
        visit = set()

        while n != 1 and n not in visit:
            visit.add(n)

            s = 0
            for digit in str(n):
                s += int(digit) * int(digit)

            n = s

        return n == 1