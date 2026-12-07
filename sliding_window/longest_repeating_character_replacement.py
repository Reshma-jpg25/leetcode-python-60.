"""LeetCode 424 — Longest Repeating Character Replacement (Medium)
Approach: Sliding window; replacements needed = window size - max frequency.
Time: O(n); space: O(1) for uppercase English letters.
"""
class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        counts = {}
        left = max_frequency = best = 0
        for right, char in enumerate(s):
            counts[char] = counts.get(char, 0) + 1
            max_frequency = max(max_frequency, counts[char])
            while right - left + 1 - max_frequency > k:
                counts[s[left]] -= 1
                left += 1
            best = max(best, right - left + 1)
        return best
