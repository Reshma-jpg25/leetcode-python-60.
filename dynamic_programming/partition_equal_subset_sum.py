class Solution:
    def canPartition(self, nums):
        total=sum(nums)
        if total%2: return False
        target=total//2; dp={0}
        for x in nums: dp|={v+x for v in dp if v+x<=target}
        return target in dp
