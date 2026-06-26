class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        d={}
        e={}
        for each in magazine:
            d[each] = 1+d.get(each,0)
        for each in ransomNote:
            e[each] = 1+e.get(each,0)
        for key in e.keys():

            if key not in  d.keys() or d[key] < e[key]:
                return False
        return True