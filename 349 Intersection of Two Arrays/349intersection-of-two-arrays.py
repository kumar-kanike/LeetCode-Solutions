class Solution:
    def intersection(self, nums1: List[int], nums2: List[int]) -> List[int]:
        if len(nums2)>=len(nums1):
            return list(set([x for x in nums2 if x in nums1]))
        if len(nums1)>len(nums2):
            return list(set([x for x in nums1 if x in nums2]))