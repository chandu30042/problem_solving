class Solution:
    def intersect(self, nums1: list[int], nums2: list[int]) -> list[int]:
        d1={}
        d2={}
        res=[]
        for i in nums1:
            if i not in d1:
                d1[i]=1
            else:
                d1[i]+=1
        for i in nums2:
            if i not in d2:
                d2[i]=1
            else:
                d2[i]+=1
        for i in d1:
            if i in d2:
                t=min(d1[i],d2[i])
                for j in range(t):
                    res.append(i)
        return res