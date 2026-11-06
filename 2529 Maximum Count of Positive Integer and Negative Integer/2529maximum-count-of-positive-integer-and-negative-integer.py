class Solution:
    def maximumCount(self, nums: list[int]) -> int:
        a,b=0,0
        for each in nums:
            if each<0:
                b+=1
            if each>0:
                a+=1
        return max(a,b)