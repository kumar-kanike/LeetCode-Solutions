class Solution:
    def threeSumClosest(self, nums: List[int], target: int) -> int:
        count=[]
        n=len(nums)
        nums.sort()
        if n==3:
            s=sum(nums)
            return s
        
        closest=nums[0]+nums[1]+nums[2]
        for i in range(n-2):
            left=i+1
            right=n-1
            while left < right:
                s=nums[i]+nums[left]+nums[right]
                if abs(s - target) < abs(closest - target):
                    closest = s      
                if s==target:
                    return s
                elif s<target:
                    left+=1
                else:

                    right-=1
        return closest