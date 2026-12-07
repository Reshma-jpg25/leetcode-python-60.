class Solution:
    def combinationSum(self, candidates, target):
        candidates.sort(); ans=[]
        def dfs(i,left,path):
            if left==0: ans.append(path[:]); return
            for j in range(i,len(candidates)):
                x=candidates[j]
                if x>left: break
                path.append(x); dfs(j,left-x,path); path.pop()
        dfs(0,target,[])
        return ans
