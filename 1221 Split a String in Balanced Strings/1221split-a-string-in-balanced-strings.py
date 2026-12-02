class Solution:
    def balancedStringSplit(self, s: str) -> int:
        r_count=0
        l_count=0
        bal=0
        for i in range(len(s)):
            if s[i]=="L":
                l_count+=1
            else:
                r_count+=1
            
            if r_count!=0 and l_count!=0:
                if r_count==l_count:
                    bal+=1
        return bal