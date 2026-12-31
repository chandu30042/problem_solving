from collections import Counter
from itertools import chain
class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        c=Counter(chain.from_iterable(edges))
        d=dict(c)
        s=sorted(d.items(),key=lambda item:item[1],reverse=True)
        for i in s:
            return i[0]
