class Solution:
    def combine(self, n: int, k: int) -> list[list[int]]:
        def solve(i,j,ans,op):
            if i==k:
                return ans.append(op.copy())
            for l in range(j,n+1):
                op.append(l)
                solve(i+1,l+1,ans,op)
                op.pop()
        ans=[]
        op=[]
        solve(0,1,ans,op)
        return ans