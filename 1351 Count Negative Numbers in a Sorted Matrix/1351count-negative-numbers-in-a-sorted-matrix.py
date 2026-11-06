class Solution:
    def countNegatives(self, grid: list[list[int]]) -> int:
        g=0
        for each in grid:
            for i in each:
                if i<0:
                    g+=1
        return g
