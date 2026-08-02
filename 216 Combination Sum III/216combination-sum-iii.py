class Solution:
    def combinationSum3(self, k: int, n: int) -> List[List[int]]:
        res=[]
        def backtrack(path,start,rem):
            if len(path)>k:
                return
            if rem<0:
                return
            if len(path)==k:
                if rem==0:
                    res.append(path[:])
                    return
            for i in range(start,10):
                if i>rem:
                    break
                path.append(i)
                backtrack(path,i+1,rem-i)
                path.pop()
        backtrack([],1,n)
        return res