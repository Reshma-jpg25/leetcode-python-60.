class Solution:
    def combinationSum2(self, candidates, target):
        candidates.sort(); ans=[]
        def dfs(i,left,path):
            if left==0: ans.append(path[:]); return
            for j in range(i,len(candidates)):
                if j>i and candidates[j]==candidates[j-1]: continue
                if candidates[j]>left: break
                path.append(candidates[j]); dfs(j+1,left-candidates[j],path); path.pop()
        dfs(0,target,[])
        return ans
