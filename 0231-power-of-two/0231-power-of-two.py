class Solution:
    def isPowerOfTwo(self, n: int) -> bool:
        c=0
        while n>0:
            n=n&(n-1)
            c+=1
        if c>1 or c==0:
            return False
        return True