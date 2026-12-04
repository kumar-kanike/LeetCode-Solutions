class Solution:
    def largestOddNumber(self, num: str) -> str:
        n=len(num)
        s=set()
        s.add('0')
        s.add('2')
        s.add('4')
        s.add('6')
        s.add('8')
        for i in range(n-1,-1,-1):
            if num[i] not in s:
                return num[0:i+1]
        return ""