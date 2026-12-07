"""LeetCode 347 — Top K Frequent Elements (Medium)
Approach: Count values, then use frequency buckets.
Time: O(n); space: O(n).
"""
from collections import Counter

class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        counts = Counter(nums)
        buckets = [[] for _ in range(len(nums) + 1)]
        for value, frequency in counts.items():
            buckets[frequency].append(value)
        answer = []
        for frequency in range(len(buckets) - 1, 0, -1):
            for value in buckets[frequency]:
                answer.append(value)
                if len(answer) == k:
                    return answer
        return answer
