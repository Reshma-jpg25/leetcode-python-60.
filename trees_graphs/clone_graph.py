class Solution:
    def cloneGraph(self, node):
        seen={}
        def dfs(x):
            if not x: return None
            if x in seen: return seen[x]
            seen[x]=Node(x.val)
            seen[x].neighbors=[dfs(y) for y in x.neighbors]
            return seen[x]
        return dfs(node)
