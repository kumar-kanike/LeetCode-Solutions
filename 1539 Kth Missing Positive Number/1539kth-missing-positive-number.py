class Solution:
    def findKthPositive(self, arr: List[int], k: int) -> int:
        start=1
        i=ans=q=0
        while i<len(arr):
            if arr[i]!=start:
                ans=start
                q+=1
                if q==k:
                    return ans
                start+=1
            else:
                start+=1
                i+=1
        if q!=k:
            need=k-q
            ans=start+(need-1)
            return ans




            

