class Solution:
    def combinationSum2(self, nums: List[int], target: int) -> List[List[int]]:
        res=[]
        nums.sort()
        def backtrack(path,start,rem):
            if rem==target:
                res.append(path[:])
                return
            if rem>target:
                return 
            for i in range(start,len(nums)):
                
                if nums[i]>target:
                    break
                if i > start and nums[i] == nums[i-1]:
                    continue
                path.append(nums[i])
                backtrack(path,i+1,rem+nums[i])
                path.pop()

            

        backtrack([],0,0)
        return res