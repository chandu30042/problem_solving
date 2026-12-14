class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        s=[]
        for i in tokens:
            if i not in '*,/,+,-':
                s.append(int(i))
            else:
                u=s.pop()
                v=s.pop()
                if i=='+':
                    s.append(v+u)
                elif i=='-':
                    s.append(v-u)
                elif i=='/':
                    s.append(int(v/u))
                elif i=='*':
                    s.append(v*u)
        return s[0]