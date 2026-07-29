class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        i=j=0
        nums.sort()
        ans=[]
        n=len(nums)
        while j<len(nums):
            if nums[i]!=nums[j]:
                s=j
                if s-i>n // 3:
                    ans.append(nums[i])
                i=j
            else:
                j+=1
        if j-i>n // 3:
            ans.append(nums[i])

        return ans