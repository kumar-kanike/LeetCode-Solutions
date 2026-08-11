class Solution:
    def titleToNumber(self, s: str) -> int:
        ans=0
        for each in s:
            ans = ans * 26 + (ord(each) - 64)
        return ans

