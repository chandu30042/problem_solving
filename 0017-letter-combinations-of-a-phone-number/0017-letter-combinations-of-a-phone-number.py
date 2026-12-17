class Solution:
    def letterCombinations(self, digits: str) -> list[str]:
        if not digits:
            return None
        mapping={
            "2":"abc",
            "3":"def",
            "4":"ghi",
            "5":"jkl",
            "6":"mno",
            "7":"pqrs",
            "8":"tuv",
            "9":"wxyz"
        }
        def solve(i,op,ans):
            if i==len(digits):
                ans.append(op)
                return
            ind=digits[i]
            for k in mapping[ind]:
                op+=k
                solve(i+1,op,ans)
                op=op[:-1]
        i=0
        op=''
        ans=[]
        solve(i,op,ans)
        return ans