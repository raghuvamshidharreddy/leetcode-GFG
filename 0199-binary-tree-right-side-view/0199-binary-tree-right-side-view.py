# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rightSideView(self, root: TreeNode | None) -> list[int]:
        def bfs(root):
            from collections import deque
            q=deque([root])
            res=[]
            level=0
            if not root:
                return []
            while(q):
                lenq=len(q)
                res.append([])
                for _ in range(lenq):
                    node=q.popleft()
                    res[level].append(node.val)
                    if node.left:
                        q.append(node.left)
                    if node.right:
                        q.append(node.right)
                level+=1
            return res
        l=bfs(root)
        ans=[]
        for i in l:
            ans.append(i[-1])
        return ans