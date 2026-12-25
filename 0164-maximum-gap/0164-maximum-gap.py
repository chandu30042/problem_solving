class Solution:
    def maximumGap(self, nums: list[int]) -> int:
        if len(nums)<2:
            return 0
        nums.sort()
        mx=0
        for i in range(1,len(nums)):
            s=nums[i]-nums[i-1]
            mx=max(mx,s)
        return mx