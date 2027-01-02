class Solution:
    def secondHighest(self, s: str) -> int:
        k=0
        d=[]
        for i in s:
            if i in '1234567890' and i not in d:
                d.append(i)
        d.sort()
        if len(d)>1:
            return int(d[-2])
        return -1