# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def levelOrder(self, root: TreeNode | None) -> list[list[int]]:
        if not root:
            return []
        que=[]
        que.append(root)
        ans=[]
        while que:
            s=len(que)
            c=[]
            for i in range(s):
                j=que.pop(0)
                c.append(j.val)
                if j.left:
                    que.append(j.left)
                if j.right:
                    que.append(j.right)
            ans.append(c)
        return ans
            

