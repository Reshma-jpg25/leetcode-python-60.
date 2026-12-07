"""LeetCode 56 — Merge Intervals (Medium)
Approach: Sort by start; merge overlapping intervals into the last result.
Time: O(n log n); space: O(n) for output.
"""
class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        intervals.sort(key=lambda item: item[0])
        merged = []
        for start, end in intervals:
            if not merged or start > merged[-1][1]:
                merged.append([start, end])
            else:
                merged[-1][1] = max(merged[-1][1], end)
        return merged
