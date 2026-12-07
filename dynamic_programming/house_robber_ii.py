class Solution:
    def rob(self, nums):
        if len(nums)==1: return nums[0]
        def run(a):
            p=q=0
            for x in a: p,q=q,max(q,p+x)
            return q
        return max(run(nums[:-1]),run(nums[1:]))
