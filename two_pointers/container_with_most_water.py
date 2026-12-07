"""LeetCode 11 — Container With Most Water (Medium)
Approach: Two pointers; move the shorter boundary inward.
Time: O(n); space: O(1).
"""
class Solution:
    def maxArea(self, height: list[int]) -> int:
        left, right = 0, len(height) - 1
        best = 0
        while left < right:
            best = max(best, (right - left) * min(height[left], height[right]))
            if height[left] < height[right]:
                left += 1
            else:
                right -= 1
        return best
