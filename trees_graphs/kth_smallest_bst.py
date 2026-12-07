class Solution:
    def kthSmallest(self, root, k):
        st=[]; x=root
        while True:
            while x: st.append(x); x=x.left
            x=st.pop(); k-=1
            if k==0: return x.val
            x=x.right
