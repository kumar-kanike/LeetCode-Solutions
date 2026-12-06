class Solution:
    def repeatedStringMatch(self, a: str, b: str) -> int:
        
        if b in a:
            return 1
        
        res=""
        count=-0
        while len(res)<=len(b):
            count+=1
            res+=a
            if b in res:
                return count
        print(res)
        res+=a
        count+=1
        if b in res:
            return count
        else:
            return -1

