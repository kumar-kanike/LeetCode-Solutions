class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen=set()
        for i,num in enumerate(nums):
            val=target-num
            if val in seen:
                return i,nums.index(val)    
            seen.add(nums[i])