class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        s=s.split(" ")
        for i in range(len(s)-1,-1,-1):
            if len(s[i])>=1:
                return len(s[i])