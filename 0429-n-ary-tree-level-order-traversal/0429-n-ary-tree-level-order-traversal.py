"""
# Definition for a Node.
class Node:
    def __init__(self, val: Optional[int] = None, children: Optional[List['Node']] = None):
        self.val = val
        self.children = children
"""

class Solution:
    def levelOrder(self, root: 'Node') -> List[List[int]]:
        from collections import deque
        if not root:
            return []
        q=deque([root])
        l=0
        res=[]
        while(q):
            lq=len(q)
            res.append([])
            for i in range(lq):
                node=q.popleft()
                res[l].append(node.val)
                if node.children:
                    q.extend(node.children)
            l+=1
        return res
