class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)

        # Step 1: Mark existing light ranges efficiently
        for i, v in enumerate(lights):
            if v > 0:
                st = max(0, i - v)
                end = min(n - 1, i + v)

                diff[st] += 1
                diff[end + 1] -= 1

        # Step 2: Fill covered indices
        vis = [False] * n
        active = 0

        for i in range(n):
            active += diff[i]
            if active > 0:
                vis[i] = True

        ans = 0

        for i in range(n):
            if not vis[i]:
                ans += 1
                vis[i] = True

                if i + 1 < n:
                    vis[i + 1] = True

                if i + 2 < n:
                    vis[i + 2] = True

        return ans