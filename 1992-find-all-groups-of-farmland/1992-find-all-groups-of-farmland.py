class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        seen = set()

        def issafe(i, j):
            return 0 <= i < len(land) and 0 <= j < len(land[0])

        def dfs(i, j):
            nonlocal r, c

            if not issafe(i, j) or land[i][j] == 0 or (i, j) in seen:
                return

            seen.add((i, j))

            r = max(r, i)
            c = max(c, j)

            dfs(i + 1, j)
            dfs(i, j + 1)

        ans = []

        for i in range(len(land)):
            for j in range(len(land[0])):
                if land[i][j] == 1 and (i, j) not in seen:

                    r, c = i, j

                    dfs(i, j)

                    ans.append([i, j, r, c])

        return ans