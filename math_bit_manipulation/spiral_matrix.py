class Solution:
    def spiralOrder(self, matrix):
        ans=[]; top=left=0; bottom=len(matrix)-1; right=len(matrix[0])-1
        while top<=bottom and left<=right:
            ans+=matrix[top][left:right+1]; top+=1
            for r in range(top,bottom+1): ans.append(matrix[r][right])
            right-=1
            if top<=bottom: ans+=matrix[bottom][left:right+1][::-1]; bottom-=1
            if left<=right:
                for r in range(bottom,top-1,-1): ans.append(matrix[r][left])
                left+=1
        return ans
