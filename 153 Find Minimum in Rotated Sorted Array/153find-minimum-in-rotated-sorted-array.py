class Solution:
    def findMin(self, nums: list[int]) -> int:
       
        n=len(nums)
        left=0
        right=n-1
        while left<=right:
            mid=left+(right-left)//2
            if nums[mid] < nums[left] and nums[mid] < nums[right]:
                if nums[right]<nums[left]:
                    right=mid
            elif nums[mid]>nums[right] and nums[right]<nums[left]:
                left=mid+1
            else:
                right=mid-1
        return nums[left]