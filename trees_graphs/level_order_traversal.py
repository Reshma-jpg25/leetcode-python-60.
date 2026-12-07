from collections import deque
class Solution:
    def levelOrder(self, root):
        if not root: return []
        q=deque([root]); ans=[]
        while q:
            level=[]
            for _ in range(len(q)):
                x=q.popleft(); level.append(x.val)
                if x.left: q.append(x.left)
                if x.right: q.append(x.right)
            ans.append(level)
        return ans
