from typing import List

class Solution:
    def findFarmland(self, land: List[List[int]]) -> List[List[int]]:
        m, n = len(land), len(land[0])

        result = []
        for i in range(m):
            for j in range(n):
                if land[i][j] == 0:
                    continue

                c1 = j
                while c1 < n and land[i][c1] == 1:
                    c1 += 1

                r1 = i
                while r1 < m and land[r1][j] == 1:
                    r1 += 1

                c1 = c1 if c1 == 0 else c1 - 1
                r1 = r1 if r1 == 0 else r1 - 1

                result.append([i, j, r1, c1])

                for k in range(i, r1 + 1):
                    for l in range(j, c1 + 1):
                        land[k][l] = 0

        return result