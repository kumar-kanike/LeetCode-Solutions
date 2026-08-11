class Solution:
    def reverseStr(self, s: str, k: int) -> str:
        ans=""
        i=0
        b=0
        while i<len(s):
            a=s[i:i+k]
            c=a[::-1]
            if b%2==0:
                ans=ans+c
                b+=1
            else:
                ans=ans+a
                b+=1
            i+=k
        return ans