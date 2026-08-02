class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        self.n=len(nums)
        res=[]
        def backtrack(path,start):
            if len(path)==self.n:
                res.append(path[:])
                return
            for i in range(self.n):
                if nums[i] in path: continue
                path.append(nums[i])
                backtrack(path,i+1)
                path.pop()

        backtrack([],0)
        return res