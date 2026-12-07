from collections import deque
class Solution:
    def canFinish(self, numCourses, prerequisites):
        g=[[] for _ in range(numCourses)]; d=[0]*numCourses
        for a,b in prerequisites: g[b].append(a); d[a]+=1
        q=deque(i for i,x in enumerate(d) if x==0); done=0
        while q:
            u=q.popleft(); done+=1
            for v in g[u]:
                d[v]-=1
                if d[v]==0: q.append(v)
        return done==numCourses
