class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        d={}
        s=[]
        res=[]
        for i in range(len(nums2)-1,-1,-1):
            while s and s[-1]<=nums2[i]:
                s.pop()
            if not s:
                d[nums2[i]]=-1
                s.append(nums2[i])
            else:
                d[nums2[i]]=s[-1]
                s.append(nums2[i])
        for i in nums1:
            res.append(d[i])
        return res