class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        visited=[0]*len(nums)
        nums.sort()
        res=[]
        def backtrack(path,start):
            if path in res:
                return 
            res.append(path[:])
            for i in range(start,len(nums)):
                path.append(nums[i])
                backtrack(path,i+1)
                path.pop()
        backtrack([],0)
        return res