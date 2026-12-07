class Solution:
    def permute(self, nums):
        ans=[]
        def dfs(path,used):
            if len(path)==len(nums): ans.append(path[:]); return
            for i,x in enumerate(nums):
                if i not in used:
                    used.add(i); path.append(x); dfs(path,used)
                    path.pop(); used.remove(i)
        dfs([],set())
        return ans
