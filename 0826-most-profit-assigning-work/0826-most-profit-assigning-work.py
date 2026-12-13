class Solution:
    def maxProfitAssignment(self, difficulty: list[int], profit: list[int], worker: list[int]) -> int:
        j=[]
        ans=0
        sorted(worker)
        for i in range(len(difficulty)):
            j.append([difficulty[i],profit[i]])
        t=sorted(j,key=lambda x:x[1])
        w=0
        while w<len(worker):
            for i in reversed(t):
                if i[0]<=worker[w]:
                    ans+=int(i[1])
                    break
            w+=1
        return ans