class Solution:
    def candy(self, ratings: list[int]) -> int:
        s,n1,n2,p=1,0,0,0
        for i in range(1,len(ratings)):
            if ratings[i]>ratings[i-1]:
                n2=0
                n1+=1
                s+=n1+1
                p=n1
            elif ratings[i]<ratings[i-1]:
                n1=0
                n2+=1
                s+=n2+(p<n2)
            else:
                n1=n2=p=0
                s+=1
        return s