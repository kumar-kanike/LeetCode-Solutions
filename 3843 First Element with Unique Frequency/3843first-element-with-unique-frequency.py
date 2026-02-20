from collections import Counter
class Solution(object):
    def firstUniqueFreq(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        freq=Counter(nums)
        freq_count=Counter(freq.values())
        for x in nums:
            if freq_count[freq[x]]!=1:
                del freq[x]
        for x in nums:
            if x in freq:
                return x
        return -1
                

                