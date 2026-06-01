class Solution:
    def findErrorNums(self, nums: List[int]) -> List[int]:
        start=0
        n=len(nums)
        while start<n:
            num=nums[start]-1
            if nums[num]!=nums[start]:
                nums[num],nums[start]=nums[start],nums[num]
            else:
                start+=1
        for i in range(len(nums)):
            if nums[i]!=i+1:
                return [nums[i],i+1]
