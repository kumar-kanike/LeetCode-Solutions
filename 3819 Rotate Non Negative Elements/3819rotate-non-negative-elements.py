class Solution:
    def rotateElements(self, nums: List[int], k: int) -> List[int]:
        indexlist=[]
        ind=[]
        for i,val in enumerate(nums):
            if val>=0:
                ind.append(i)
                indexlist.append(val)
        if not indexlist:
            return nums
        k %= len(indexlist)
        indexlist = indexlist[k:] + indexlist[:k]
        for i in range(len(ind)):
            nums[ind[i]]=indexlist[i]
        return nums
        
                
        