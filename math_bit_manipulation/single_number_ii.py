class Solution:
    def singleNumber(self, nums):
        ans=0
        for bit in range(32):
            if sum((x>>bit)&1 for x in nums)%3: ans|=1<<bit
        return ans-(1<<32) if ans>=(1<<31) else ans
