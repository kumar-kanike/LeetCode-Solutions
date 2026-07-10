class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        n=len(coins)
        m=amount+1
        inf=float('inf')
        dp=[inf]*m
        dp[0]=0
        for rem in range(1,amount+1):
            for j in range(n):
                rem_amount=rem-coins[j]
                if rem_amount>=0:
                    dp[rem]=min(dp[rem],1+dp[rem_amount])
        print(dp)
        return -1 if dp[amount]==inf else dp[amount]