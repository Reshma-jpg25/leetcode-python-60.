from collections import deque
class Solution:
    def orangesRotting(self, grid):
        m,n=len(grid),len(grid[0]); q=deque(); fresh=0
        for r in range(m):
            for c in range(n):
                if grid[r][c]==2: q.append((r,c))
                elif grid[r][c]==1: fresh+=1
        t=0
        while q and fresh:
            for _ in range(len(q)):
                r,c=q.popleft()
                for a,b in ((r+1,c),(r-1,c),(r,c+1),(r,c-1)):
                    if 0<=a<m and 0<=b<n and grid[a][b]==1:
                        grid[a][b]=2; fresh-=1; q.append((a,b))
            t+=1
        return t if fresh==0 else -1
