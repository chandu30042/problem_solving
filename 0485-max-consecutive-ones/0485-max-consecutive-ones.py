class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        l=0
        r=0
        m=0
        while(r<len(nums)):
            if nums[r]==1:
                m=max(m,r-l+1)
            else:
                l=r+1
            r+=1
        return m


