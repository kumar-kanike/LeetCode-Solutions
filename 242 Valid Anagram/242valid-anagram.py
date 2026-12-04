class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!=len(t): return False
        for each in t:
            if each in s:
                s=s.replace(each,"",1)
            else:
                return False
        return True