class Solution:
    def firstUniqueEven(self, nums: list[int]) -> int:
        d={}
        for i in range(len(nums)):
            if nums[i]%2==0:
                if nums[i] not in d:
                    d[nums[i]]=1
                else:
                    d[nums[i]]+=1
        for key,value in d.items():
            if value==1:
                return key

        return -1
            