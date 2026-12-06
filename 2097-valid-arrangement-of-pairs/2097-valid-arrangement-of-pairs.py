from collections import defaultdict, deque
class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        graph = defaultdict(deque)
        in_deg = defaultdict(int)
        out_deg = defaultdict(int)

        for u, v in pairs:
            graph[u].append(v)
            out_deg[u] += 1
            in_deg[v] += 1
        
        # Pick the mandatory start node if an open Eulerian trail exists
        start = pairs[0][0]
        for u in out_deg:
            if out_deg[u] - in_deg[u] == 1:
                start = u
                break
        # DFS
        route = []
        def dfs(node):
            while graph[node]:
                v = graph[node].pop()
                dfs(v)
            route.append(node)
        
        dfs(start)
        route.reverse() # reverse to get correct route
        ans = [[route[i], route[i + 1]] for i in range(len(route) - 1)]
        return ans
            
            