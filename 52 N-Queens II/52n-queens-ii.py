class Solution:
    def totalNQueens(self, n: int) -> int:
        if n==1:
            return n
        board=[["."]*n for _ in range(n)]
        res=0
        def nqueens(row,colSet,digSet,antiDigSet):
            nonlocal res
            if row==n:
                print("DAm")
                res+=1
                print(res)
                return 
            for col in range(n):
                if col in colSet or (row-col) in digSet or (row+col) in antiDigSet:
                    continue
                colSet.add(col)
                digSet.add(row-col)
                antiDigSet.add(row+col)

                nqueens(row+1,colSet,digSet,antiDigSet)
                colSet.remove(col)
                digSet.remove(row-col)
                antiDigSet.remove(row+col)
        nqueens(0,set(),set(),set())
        return res