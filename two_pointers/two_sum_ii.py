class Solution:
    def twoSum(self, numbers, target):
        l,r=0,len(numbers)-1
        while l<r:
            x=numbers[l]+numbers[r]
            if x==target: return [l+1,r+1]
            if x<target: l+=1
            else: r-=1
        return []
