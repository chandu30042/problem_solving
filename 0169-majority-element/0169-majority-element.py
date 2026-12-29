class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        d={}
        n=len(nums)
        mx=0
        ans=0
        for i in nums:
            if i not in d:
                d[i]=1
            else:
                d[i]+=1
        for i in d:
            if d[i] > n//2:
                mx=max(mx,d[i])
                if mx==d[i]:
                    ans=i
        return ans