class Solution:
    def insert(self, arr: List[List[int]], new: List[int]) -> List[List[int]]:
        ans=[]
        i=0
        n=len(arr)
        while i<n and arr[i][1]<new[0]:
            ans.append(arr[i])
            i+=1
        while i<n and arr[i][0]<=new[1]:
            new[0]=min(new[0],arr[i][0])
            new[1]=max(new[1],arr[i][1])
            i+=1
        ans.append(new)
        while i<n:
            ans.append(arr[i])
            i+=1
        return ans