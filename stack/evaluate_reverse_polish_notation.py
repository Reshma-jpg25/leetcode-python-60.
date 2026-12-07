class Solution:
    def evalRPN(self, tokens):
        st=[]
        for t in tokens:
            if t in "+-*/":
                b,a=st.pop(),st.pop()
                if t=="+": v=a+b
                elif t=="-": v=a-b
                elif t=="*": v=a*b
                else: v=int(a/b)
                st.append(v)
            else: st.append(int(t))
        return st[-1]
