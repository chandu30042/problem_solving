class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        d=0
        for i in arr:
            if arr.count(i)==1:
                d+=1
                if d==k:
                    return i
        return ""