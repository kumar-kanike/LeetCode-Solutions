class Solution:
    def hammingWeight(self, n: int) -> int:
        s=list(bin(n))
        stack=[]
        for i in range(len(s)):
            if s[i]=='1':
                stack.append(s[i])
        return len(stack)