class Solution:
    def findDifference(self, nums1: list[int], nums2: list[int]) -> list[list[int]]:
        set_nums1 = set(nums1)
        set_nums2 = set(nums2)

        return [list(set_nums1 - set_nums2),list(set_nums2 - set_nums1)]
