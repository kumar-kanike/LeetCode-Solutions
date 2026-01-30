class Solution:
    def minimumPrefixLength(self, nums: List[int]) -> int:
        i=len(nums)-1
        ans=0
        if len(nums) ==0 or len(nums)==1:
            return 0
        while i>0:
            if nums[i]>nums[i-1]:
                i=i-1
            else:
                ans=i
                break
        return ans