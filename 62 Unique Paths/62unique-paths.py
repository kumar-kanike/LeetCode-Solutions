class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        dp=[[-1]*n for _ in range(m)]
        for i in range(n):
            dp[0][i]=1
        for i in range(m):
            dp[i][0]=1
        for i in range(1,m):
            for j in range(1,n):
                dp[i][j]=dp[i-1][j]+dp[i][j-1]
        print(dp)
        return dp[m-1][n-1]
        
        """
        def recursion(x,y):
            if x==0 and y==0: return 1
            if x<0 or y<0: return 0
            if dp[x][y]!=-1: return dp[x][y]
            dp[x][y]=recursion(x-1,y)+recursion(x,y-1)
            return dp[x][y]
        return recursion(m-1,n-1)
        """