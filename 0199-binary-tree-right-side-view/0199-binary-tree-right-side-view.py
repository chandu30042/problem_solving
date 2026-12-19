# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rightSideView(self, root: TreeNode | None) -> list[int]:
        if not root:
            return []
        q=[]
        q.append(root)
        ans=[]
        while q:
            c=[]
            s=len(q)
            for i in range(s):
                j=q.pop(0)
                c.append(j.val)
                if j.left:
                    q.append(j.left)
                if j.right:
                    q.append(j.right)
            ans.append(c[-1])
        return ans