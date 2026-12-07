class Solution:
    def searchMatrix(self, matrix, target):
        if not matrix: return False
        n=len(matrix[0]); l,r=0,len(matrix)*n-1
        while l<=r:
            m=(l+r)//2; x=matrix[m//n][m%n]
            if x==target: return True
            if x<target: l=m+1
            else: r=m-1
        return False
