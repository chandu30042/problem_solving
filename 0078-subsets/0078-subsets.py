class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        def solve(nums,op,ans,i):
            if i==len(nums):
                return ans.append(op.copy())
            solve(nums,op,ans,i+1)
            c=nums[i]
            op.append(c)
            solve(nums,op,ans,i+1)
            op.pop()
        ans=[]
        op=[]
        i=0
        solve(nums,op,ans,i)
        return ans