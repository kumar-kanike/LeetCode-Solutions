class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        nge={}
        stack=[]
        for i in range(len(nums2)-1,-1,-1):

            if not stack:
                nge[nums2[i]]=-1
                stack.append(nums2[i])
            
            else:
                top=stack[-1]
                if top>nums2[i]:
                    nge[nums2[i]]=top
                    stack.append(nums2[i])
                else:
                    while stack and top<nums2[i]:
                        stack.pop()
                        if not stack:
                            break
                        top=stack[-1]
                    
                    if stack:
                        nge[nums2[i]]=top
                        stack.append(nums2[i])
                    else:
                        nge[nums2[i]]=-1
                        stack.append(nums2[i])
        print(nge)
        ans=[]
        for each in nums1:
            ans.append(nge[each])
        return ans