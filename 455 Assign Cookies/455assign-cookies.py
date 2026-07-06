class Solution:
    def findContentChildren(self, g: List[int], s: List[int]) -> int:
        g.sort()
        s.sort()
        content=0
        i=0
        while i<len(s) and content<len(g) :
            if s[i] >= g[content]:
                content+=1
            i+=1
        return content
