class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        mn=201
        ans=''
        for i in range(len(strs)):
            if len(strs[i])<mn:
                mn=len(strs[i])
        for j in range(mn):
            d={}
            s=[]
            for i in range(len(strs)):
                s.append(strs[i][j])
            for i in s:
                if i not in d:
                    d[i]=1
                else:
                    d[i]+=1
            if len(d)>1:
                break
            else:
                ans+=strs[0][j]
        return ans

