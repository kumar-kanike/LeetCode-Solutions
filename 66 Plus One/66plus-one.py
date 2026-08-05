class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        s=""
        for each in digits:
            s+=str(each)
        s=int(s)
        s=str(s+1)
        digits=[]
        for each in s:
            digits.append(int(each))
        return digits
