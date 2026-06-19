class Solution:
    def nextGreaterElements(self, nums: List[int]) -> List[int]:
        res=[-1]*len(nums)
        stack=[]
        def monotonic(topval,curval):
            return topval<=curval
        for _ in range(2):
            for i in range(len(nums)-1,-1,-1):
                curval=nums[i]
                if not stack:
                    stack.append(curval)
                else:
                    topval=stack[-1]
                    while stack and monotonic(topval,curval):
                        stack.pop()
                        if stack:
                            topval=stack[-1]
                    if stack:
                        res[i]=stack[-1]
                    stack.append(curval)
        return res



