class Solution:
    def findUnsortedSubarray(self, nums: List[int]) -> int:
        a=list(nums)
        a.sort()
        print(a,nums)
        n=len(nums)
        left=0
        right=n-1
        if n<=1:
            return 0
        for _ in range(len(a)):
            if a[left]==nums[left] and a[right]==nums[right]:
                left+=1
                right-=1
            elif a[left]==nums[left]:
                left+=1
            elif a[right]==nums[right]:
                right-=1
            else:
                pass
        if left == n:
            return 0
        return right-left+1
