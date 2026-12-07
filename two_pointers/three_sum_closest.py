class Solution:
    def threeSumClosest(self, nums, target):
        nums.sort(); best=sum(nums[:3])
        for i in range(len(nums)-2):
            l,r=i+1,len(nums)-1
            while l<r:
                x=nums[i]+nums[l]+nums[r]
                if abs(x-target)<abs(best-target): best=x
                if x<target: l+=1
                elif x>target: r-=1
                else: return x
        return best
