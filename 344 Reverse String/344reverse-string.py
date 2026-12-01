class Solution:
    def reverseString(self, nums: list[str]) -> None:
        """
        Do not return anything, modify s in-place instead.
        """
        i=0
        j=len(nums)-1
        while i<=j:
            nums[i],nums[j]=nums[j],nums[i]
            i+=1
            j-=1