class Solution:
    def minAddToMakeValid(self, s: str) -> int:
        if s=="":
            return True
        count=0
        val=0
        for each in s:
            if each=='(':
                count+=1
            else:
                if count>0:
                    count-=1
                else:
                    val+=1
        return count+val
