class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        for i, num in enumerate(nums):
            if sum(nums[0:i]) == sum(nums[i+1:]):
                return i

        return -1
