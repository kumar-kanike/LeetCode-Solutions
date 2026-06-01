class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        start=0
        while start<len(nums):
            num=nums[start]-1
            if nums[num]!=nums[start]:
                nums[start],nums[num]=nums[num],nums[start]
            else:
                start+=1
        for i in range(0,len(nums)):
            if nums[i]!=i+1:
                return nums[i]
        return []
