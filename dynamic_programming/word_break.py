class Solution:
    def wordBreak(self, s, wordDict):
        words=set(wordDict); dp=[False]*(len(s)+1); dp[0]=True
        for end in range(1,len(s)+1):
            dp[end]=any(dp[i] and s[i:end] in words for i in range(end))
        return dp[-1]
