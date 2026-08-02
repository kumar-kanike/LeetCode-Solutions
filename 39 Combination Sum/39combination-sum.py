class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res=[]
        visited=[0]*len(nums)
        def backtrack(path,start):
            if sum(path)==target:
                res.append(path[:])
                return
            if sum(path)>target:
                return 
            for i in range(start,len(nums)):
                path.append(nums[i])
                backtrack (path,i)
                path.pop()
        backtrack([],0)
        return res