class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        p=[]
        p1=[]
        for i in s:
            if i != '#':
                p.append(i)
            elif i == '#' and len(p)>0:
                p.pop()
        for i in t:
            if i != '#':
                p1.append(i)
            elif i == '#' and len(p1)>0:
                p1.pop()
        if p==p1:
            return True
        return False