class Solution:
    def replaceDigits(self, s: str) -> str:
        lst=list(s)
        for i in range(1,len(lst),2):
            lst[i]=chr(ord(lst[i-1])+int(lst[i]))
        return ''.join(lst)