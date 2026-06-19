class Solution(object):
    def nextGreaterElement(self, nums1, nums2):
        """
        :type nums1: List[int]
        :type nums2: List[int]
        :rtype: List[int]
        """
        stack=[]
        curval=None
        res=[]
        ans=[]
        def propertyy(curval,topval):
            return topval<curval
        for i in range(len(nums2)-1,-1,-1):
            curval=nums2[i]
            if not stack:
                ans.append(-1)
                stack.append(curval)
            else:
                topval=stack[-1]
                while stack and propertyy(curval,topval):
                    stack.pop()
                    if stack:
                        topval=stack[-1]
                if not stack:
                    ans.append(-1)
                    stack.append(curval)
                else:
                    ans.append(stack[-1])
                    stack.append(curval)
                    
        ans=ans[::-1]
        print(ans)
        for each in nums1:
            i=nums2.index(each)
            res.append(ans[i])
        return res