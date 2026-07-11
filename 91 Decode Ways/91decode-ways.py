class Solution:
    def numDecodings(self, s: str) -> int:
        dp={}
        def fun(remS):
            if remS =="": return 1
            if remS in dp: return dp[remS]
            n=len(remS)
            oneDigit=remS[n-1:]
            twoDigit=remS[n-2:] if n>=2 else ""
            ans=0
            if oneDigit!="0":
                ans+=fun(remS[:n-1])
            if len(twoDigit)==2 and "10"<=twoDigit<="26":
                ans+=fun(remS[:n-2])
            dp[remS]=ans
            return ans

        return fun(s)