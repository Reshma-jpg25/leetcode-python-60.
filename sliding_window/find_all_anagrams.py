from collections import Counter
class Solution:
    def findAnagrams(self, s, p):
        need=Counter(p); win=Counter(); ans=[]; l=0
        for r,ch in enumerate(s):
            win[ch]+=1
            if r-l+1>len(p):
                old=s[l]; win[old]-=1
                if win[old]==0: del win[old]
                l+=1
            if r-l+1==len(p) and win==need: ans.append(l)
        return ans
