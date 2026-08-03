class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        i=j=0
        nums.sort()
        max=0
        MAX=0
        while j<len(nums):
            if nums[i]!=nums[j]:
                s=j-1
                if max<s-i:
                    max=s-i
                    MAX=nums[i]
                i=j
            else:
                j+=1
        if nums[i]==nums[j-1]:
            s=j
            if max<s-i:
                max=s-i
                MAX=nums[i]

        return MAX