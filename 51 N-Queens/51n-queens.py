class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        board=[["."]*n for _ in range(n)]
        res=[]

        def nqueens(row,antiDigSet,colSet,digSet):
            
            if row==n:
                res.append(["".join(r)for r in board])
                print(res)
                return 
            for col in range(n):
                if col in colSet or (row-col) in digSet or (row+col) in antiDigSet:
                    continue
                board[row][col]="Q"
                colSet.add(col)
                digSet.add(row-col)
                antiDigSet.add(row+col)

                nqueens(row+1,antiDigSet,colSet,digSet)

                board[row][col]="."
                colSet.remove(col)
                digSet.remove(row-col)
                antiDigSet.remove(row+col)

                
        nqueens(0,set(),set(),set())
        return res
