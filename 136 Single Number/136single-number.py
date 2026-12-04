class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        s=set()
        a=set()
        unq=0
        for each in nums:
            if each in s:
                try:
                    a.remove(each)
                except (ValueError, KeyError):
                    pass
            else:
                s.add(each)
                a.add(each)
        for each in a:
            return each