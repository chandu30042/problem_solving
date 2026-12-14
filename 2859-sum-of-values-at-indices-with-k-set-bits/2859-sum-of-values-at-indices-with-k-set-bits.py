class Solution:
    def sumIndicesWithKSetBits(self, nums: List[int], k: int) -> int:
        s=0
        for i in range(len(nums)):
            c=0
            n=i
            while n>0:
                n=n&(n-1)
                c+=1
            if c==k:
                s+=nums[i]
        return s