class Solution:
    def sortedSquares(self, nums: List[int]) -> List[int]:
        n=len(nums)
        res=[0]*n
        i=0
        j=n-1
        f=n-1
        while i<=j:
            if abs(nums[i])>nums[j]:
                res[f]= nums[i]*nums[i]
                i+=1
            else:
                res[f]=nums[j]*nums[j]
                j-=1
                
            f-=1

        return res



        