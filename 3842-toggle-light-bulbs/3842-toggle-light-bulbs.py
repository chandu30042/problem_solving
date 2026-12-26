class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        d={}
        for i in bulbs:
            if i not in d:
                d[i]=1
            else:
                d[i]+=1
        ans=[]
        for i in d:
            if d[i]&1==1:
                ans.append(i)
        ans.sort()
        return ans