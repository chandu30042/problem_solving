# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxDepth(self, root: TreeNode | None) -> int:
        if not root:
            return 0
        que=[]
        que.append(root)
        ans=[]
        c1=0
        while que:
            c=[]
            s=len(que)
            for i in range(s):
                j=que.pop(0)
                c.append(j.val)
                if j.left:
                    que.append(j.left)
                if j.right:
                    que.append(j.right)
            ans.append(c)
            c1+=1
        return c1
