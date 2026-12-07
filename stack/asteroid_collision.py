class Solution:
    def asteroidCollision(self, asteroids):
        st=[]
        for x in asteroids:
            alive=True
            while alive and x<0 and st and st[-1]>0:
                if st[-1]<-x: st.pop()
                elif st[-1]==-x: st.pop(); alive=False
                else: alive=False
            if alive: st.append(x)
        return st
