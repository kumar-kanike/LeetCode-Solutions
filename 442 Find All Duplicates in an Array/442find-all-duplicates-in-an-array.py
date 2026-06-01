class Solution:
    def findDuplicates(self, nums: List[int]) -> List[int]:
        start=0
        while start<len(nums):
            num=nums[start]-1
            if nums[num]!=nums[start]:
                nums[start],nums[num]=nums[num],nums[start]
            else:
                start+=1
        res=[]
        for i in range(0,len(nums)):
            if nums[i]!=i+1:
                res.append(nums[i])
        return res
