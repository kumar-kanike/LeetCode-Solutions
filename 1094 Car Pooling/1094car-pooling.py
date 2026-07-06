class Solution:
    def carPooling(self, trips: List[List[int]], capacity: int) -> bool:
        loc=[0]*1001
        for i in range(len(trips)):
            [passengers,fromm ,to]=trips[i]
            loc[fromm]=loc[fromm]+passengers
            loc[to]=loc[to]-passengers
        print(loc)
        used=0
        for i in range(len(loc)):
            used=used+loc[i]
            if used>capacity:
                return False
        return True