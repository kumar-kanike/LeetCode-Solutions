class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        max_prod=nums[0]
        min_prod=nums[0]
        tot_max=nums[0]
        if len(nums)==1:
            return nums[0]
        for i in range(1,len(nums)):
            current=nums[i]
            prev_max=max_prod
            max_prod=max(prev_max*current,min_prod*current,current)
            min_prod=min(prev_max*current,min_prod*current,current)
            tot_max=max(max_prod,tot_max)
        return tot_max