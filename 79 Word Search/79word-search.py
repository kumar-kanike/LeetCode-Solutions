class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        m,n=len(board),len(board[0])
        self.res=False
        def backtrack(x,y,nextind):
            if nextind==len(word):
                self.res=True
                return
            org=board[x][y]
            board[x][y]="#"
            if x>0 and board[x-1][y]==word[nextind]:
                backtrack(x-1,y,nextind+1)
            if y>0 and board[x][y-1]==word[nextind]:
                backtrack(x,y-1,nextind+1)
            if y<n-1 and board[x][y+1]==word[nextind]:
                backtrack(x,y+1,nextind+1)
            if x<m-1 and board[x+1][y]==word[nextind]:
                backtrack(x+1,y,nextind+1)
            board[x][y]=org
        for i in range(m):
            for j in range(n):
                if board[i][j]==word[0]:
                    backtrack(i,j,1)
                    if self.res:
                        return True
        return self.res

