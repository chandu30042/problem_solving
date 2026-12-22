class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        d={}
        for i in s:
            if i not in d:
                d[i]=1
            else:
                d[i]+=1
        t=dict(sorted(d.items(),key=lambda item:item[1],reverse=True))
        p=0
        ans=0
        for i in t:
            if p<k:
                p+=1
            else:
                ans+=t[i]
        return ans