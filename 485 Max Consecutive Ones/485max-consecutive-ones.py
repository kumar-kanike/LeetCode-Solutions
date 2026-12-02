class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        i=0
        largest=0
        n=len(nums)
        while i<n:
            count=0
            if nums[i]==1:
                while i<n and nums[i]==1:
                    count+=1
                    i+=1
                largest=max(count,largest)
            i+=1
        return largest