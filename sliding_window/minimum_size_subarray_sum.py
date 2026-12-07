class Solution:
    def minSubArrayLen(self, target, nums):
        l=total=0; ans=len(nums)+1
        for r,x in enumerate(nums):
            total+=x
            while total>=target:
                ans=min(ans,r-l+1); total-=nums[l]; l+=1
        return 0 if ans==len(nums)+1 else ans
