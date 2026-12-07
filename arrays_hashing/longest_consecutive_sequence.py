class Solution:
    def longestConsecutive(self, nums):
        s=set(nums); ans=0
        for x in s:
            if x-1 not in s:
                n=1
                while x+n in s: n+=1
                ans=max(ans,n)
        return ans
