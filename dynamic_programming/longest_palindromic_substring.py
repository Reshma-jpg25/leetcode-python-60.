class Solution:
    def longestPalindrome(self, s):
        ans=""
        for c in range(len(s)):
            for l,r in ((c,c),(c,c+1)):
                while l>=0 and r<len(s) and s[l]==s[r]:
                    if r-l+1>len(ans): ans=s[l:r+1]
                    l-=1; r+=1
        return ans
