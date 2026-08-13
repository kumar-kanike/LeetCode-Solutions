class Solution:
    def romanToInt(self, s: str) -> int:
        d={
            "I" : 1,
            "V" : 5,
            "X" : 10,
            "L" : 50,
            "C" : 100,
            "D" : 500,
            "M" :1000 }
        ans=0
        for i in range(len(s)):
            val=d[s[i]]
            if i>0 and d[s[i-1]]<d[s[i]]:
                ans-=d[s[i-1]]
                a=d[s[i]]-d[s[i-1]]
                ans+=a
            else:
                ans+=val
        return ans

