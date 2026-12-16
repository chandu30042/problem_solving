class Solution:
    d={}
    def tribonacci(self, n: int) -> int:
        if n in self.d:
            trib=self.d[n]
        if n==0:
            return 0
        if n==1:
            return 1
        if n==2:
            return 1
        if n not in self.d:
            self.d[n]=self.tribonacci(n-1)+self.tribonacci(n-2)+self.tribonacci(n-3)
        return self.d[n]

        