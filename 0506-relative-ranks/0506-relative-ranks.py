class Solution:
    def findRelativeRanks(self, score: list[int]) -> list[str]:
        dum=score.copy()
        dum=sorted(dum,reverse=True)
        res=[]
        for i in score:
            for j in range(len(dum)):
                if i==dum[j]:
                    if j==0:
                        res.append("Gold Medal")
                    elif j==1:
                        res.append("Silver Medal")
                    elif j==2:
                        res.append("Bronze Medal")
                    else:
                        res.append(str(j+1))
        return res