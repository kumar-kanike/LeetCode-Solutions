class Solution:
    def firstUniqChar(self, s: str) -> int:
        d={}
        for each in s:
            d[each] = 1+d.get(each,0)
        for key,val in enumerate(s):
            if d[val] == 1:
                return key
        return -1
