class Solution:
    def rearrangeArray(self, nums: list[int]) -> list[int]:
        pos=[]
        neg=[]
        for each in nums:
            if each>0:
                pos.append(each)
            else:
                neg.append(each)
        ans=[]
        for i in range(len(pos)):
            ans.append(pos[i])
            ans.append(neg[i])
        return ans