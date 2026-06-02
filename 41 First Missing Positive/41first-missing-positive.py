class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        nums=sorted(list(set(nums)))
        start=1
        for i in range(len(nums)):
            if nums[i]>0:
                if nums[i]!=start:
                    return start
                else:
                    start+=1
        return start
