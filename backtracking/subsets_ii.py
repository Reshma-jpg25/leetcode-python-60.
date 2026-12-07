class Solution:
    def subsetsWithDup(self, nums):
        nums.sort(); ans=[]; path=[]
        def dfs(i):
            ans.append(path[:])
            for j in range(i,len(nums)):
                if j>i and nums[j]==nums[j-1]: continue
                path.append(nums[j]); dfs(j+1); path.pop()
        dfs(0)
        return ans
