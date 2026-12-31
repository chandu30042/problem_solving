from collections import Counter
class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        f=Counter(arr)
        d=0
        for i in arr:
            if f[i]==1:
                d+=1
                if d==k:
                    return i
        return ""