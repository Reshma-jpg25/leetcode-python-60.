class Solution:
    def minMeetingRooms(self, intervals):
        starts=sorted(x[0] for x in intervals); ends=sorted(x[1] for x in intervals)
        rooms=i=best=0
        for s in starts:
            if s<ends[i]: rooms+=1
            else: i+=1
            best=max(best,rooms)
        return best
