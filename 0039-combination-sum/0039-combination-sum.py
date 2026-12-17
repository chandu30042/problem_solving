class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        def solve(target,op,i):
            if target<0:
                return
            if target==0:
                ans.append(op.copy())
                return
            for k in range(i,len(candidates)):
                op.append(candidates[k])
                solve(target-candidates[k],op,k)
                op.pop()
        ans=[]
        op=[]
        solve(target,op,0)
        return ans