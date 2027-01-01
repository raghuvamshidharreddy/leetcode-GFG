# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def distanceK(self, root: TreeNode, target: TreeNode, k: int) -> List[int]:
        from collections import deque
        def find(node):
            if not node:
                return 
            if node==target:
                return node
            return find(node.left) or find(node.right)
        def dfs(node,par):
            if not node:
                return 
            parent_nodes[node]=par
            dfs(node.left,node)
            dfs(node.right,node)
        def bfs():
            while(q):
                for _ in range(len(q)):
                    node,k=q.popleft()
                    for nei in (node.left,node.right,parent_nodes[node]):
                        if (nei) and (nei not in visited):
                            q.append((nei,k-1))
                            visited.add(node)
                    if k==0:
                        ans.append(node.val)
        s_n=find(root)
        parent_nodes={}
        dfs(root,None)
        ans=[]
        visited={s_n}
        q=deque([(s_n,k)])
        bfs()
        print(ans)
        return ans

