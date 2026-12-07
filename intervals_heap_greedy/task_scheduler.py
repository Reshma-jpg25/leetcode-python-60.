from collections import Counter
class Solution:
    def leastInterval(self, tasks, n):
        c=Counter(tasks); high=max(c.values())
        ties=sum(v==high for v in c.values())
        return max(len(tasks),(high-1)*(n+1)+ties)
