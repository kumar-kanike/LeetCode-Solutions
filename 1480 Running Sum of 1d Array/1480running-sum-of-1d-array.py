class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        a,b=0,0
        for i in range(len(nums)):
            a=nums[i]
            b+=a
            nums[i]=b
        return nums
