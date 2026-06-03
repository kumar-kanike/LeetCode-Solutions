class Solution:
    def findDisappearedNumbers(self, nums: List[int]) -> List[int]:
        n=len(nums)
        res=[]
        start=0
        while start<n:
            num=nums[start]-1
            if nums[num]!=nums[start]:
                nums[start],nums[num]=nums[num],nums[start]
            else:
                start+=1
        for i in range(n):
            if nums[i]!=i+1:
                res.append(i+1)
        if res is None:
            return n
        else:
            return res
