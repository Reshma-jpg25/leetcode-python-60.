class Solution:
    def isValidBST(self, root):
        def dfs(x,lo,hi):
            if not x: return True
            if not lo<x.val<hi: return False
            return dfs(x.left,lo,x.val) and dfs(x.right,x.val,hi)
        return dfs(root,float("-inf"),float("inf"))
