class Solution:
    def findErrorNums(self, nums: list[int]) -> list[int]:
        d={}
        for i in nums:
            if i not in d:
                d[i]=1
            else:
                d[i]+=1
                mx=i
        for i in range(1,len(nums)+1):
            if i not in d:
                return [mx,i]