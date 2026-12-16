class Solution:
    def fib(self, n: int) -> int:
        return fub(n)
def fub(n):
    if n==0:
        return 0
    if n==1:
        return 1
    return fub(n-1)+fub(n-2)
