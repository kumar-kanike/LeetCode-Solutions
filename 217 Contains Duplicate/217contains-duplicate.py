class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        s=set()
        for each in nums:
            if each in s:
                return True
            else:
                s.add(each)
        return False