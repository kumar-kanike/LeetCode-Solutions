class Solution:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        n=len(nums)
        res=[]
        visited=[0]*n
        def backtrack(path,start):
            if len(path)==n:
                if path not in res:
                    res.append(path[:])
                    return 
            for i in range(len(nums)):
                if visited[i]==1:
                   continue
                path.append(nums[i])
                visited[i]=1
                backtrack(path,i)
                visited[i]=0
                path.pop()
                
        

        backtrack([],0)
        return res