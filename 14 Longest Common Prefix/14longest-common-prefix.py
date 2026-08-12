class Solution:
    def longestCommonPrefix(self, s: List[str]) -> str:
        if not s:
            return ""
        ans=""
        k=len(s)
        prefix=s[0]
        for i in range(1,k):
            
            while not s[i].startswith(prefix):
                prefix=prefix[:len(prefix)-1]
            if prefix=="":
                return prefix
        return prefix