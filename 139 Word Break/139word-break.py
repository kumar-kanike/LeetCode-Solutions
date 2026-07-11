class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        dp={}
        def fun(remS):
            if remS=="":
                return True
            if remS in dp:
                return dp[remS]
            res=False
            for i in range(len(remS)):
                substr=remS[:i+1]
                if substr in wordDict and fun(remS[i+1:]):
                    res=True
                    break
            dp[remS]=res
            return res
        return fun(s)