class Solution:
    def removeOuterParentheses(self, s: str) -> str:
        level=-1
        ans=""
        for i in range(len(s)):
            if s[i]=="(":
                level+=1
                if level:
                    ans+=s[i]
                
            else:
                
                if level:
                    ans+=s[i]
                level-=1
        return ans
