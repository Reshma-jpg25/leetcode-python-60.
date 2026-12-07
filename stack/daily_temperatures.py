"""LeetCode 739 — Daily Temperatures (Medium)
Approach: Monotonic decreasing stack of unresolved day indices.
Time: O(n); space: O(n).
"""
class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        answer = [0] * len(temperatures)
        stack = []
        for day, temperature in enumerate(temperatures):
            while stack and temperatures[stack[-1]] < temperature:
                previous = stack.pop()
                answer[previous] = day - previous
            stack.append(day)
        return answer
