from collections import deque
class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        m=len(grid)
        n=len(grid[0])
        q=deque()
        for i in range(m):
            for j in range(n):
                if grid[i][j]==2:
                    q.append((i,j,0))

        maxi=0

        while q:
            x,y,level=q.popleft()

            if x>0 and grid[x-1][y]==1:#TOP
                grid[x-1][y]=2
                q.append((x-1,y,level+1))

            if x<m-1 and grid[x+1][y]==1:#DOWn
                grid[x+1][y]=2
                q.append((x+1,y,level+1))

            if y>0 and grid[x][y-1]==1:#LEFT
                grid[x][y-1]=2
                q.append((x,y-1,level+1))

            if y<n-1 and grid[x][y+1]==1:#RIGHT
                grid[x][y+1]=2
                q.append((x,y+1,level+1))

            maxi=max(maxi,level)
        
        for i in range(m):
            for j in range(n):
                if grid[i][j]==1:
                    return -1
        return maxi
