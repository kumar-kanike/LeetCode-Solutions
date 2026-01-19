class Solution:
    def longestOnes(self, nums: List[int], k: int) -> int:
        start=0
        freq={}
        zeros=0
        maxarray=0
        for end in range(len(nums)):
            if nums[end]==0:
                zeros+=1
            while zeros>k:
                if nums[start]==0:
                    zeros-=1
                start+=1
            maxarray=max(maxarray,end-start+1)
        return maxarray


        