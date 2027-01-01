# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, n: int) -> int:
        l=1
        r=n
        res=1
        while l<=r:
            m=(l+r)//2
            temp=isBadVersion(m)
            if not temp:
                l=m+1
            else:
                r=m-1
                res=m
        return res