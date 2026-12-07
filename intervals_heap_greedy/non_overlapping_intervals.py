class Solution:
    def eraseOverlapIntervals(self, intervals):
        intervals.sort(key=lambda x:x[1]); end=float("-inf"); removed=0
        for s,e in intervals:
            if s<end: removed+=1
            else: end=e
        return removed
