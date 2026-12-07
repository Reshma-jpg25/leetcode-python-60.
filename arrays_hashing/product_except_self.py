"""LeetCode 238 — Product of Array Except Self (Medium)
Approach: Build prefix products, then multiply by suffix products.
Time: O(n); extra space: O(1), excluding output.
"""
class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        result = [1] * len(nums)
        prefix = 1
        for i in range(len(nums)):
            result[i] = prefix
            prefix *= nums[i]
        suffix = 1
        for i in range(len(nums) - 1, -1, -1):
            result[i] *= suffix
            suffix *= nums[i]
        return result
