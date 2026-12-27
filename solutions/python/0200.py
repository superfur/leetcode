import random
import sys
from typing import List


class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        """
        200. 岛屿数量
        洪水填充：逐格扫描，遇到 '1' 说明碰到一座新岛，计数 +1，
        然后从它出发把上下左右连通的 '1' 全部改成 '0'（"淹掉"整座岛），之后不会再被重复计数。
        网格最大 300×300，全是陆地时递归 DFS 深度可达 9 万层，所以用显式栈代替递归。
        入栈时就置 '0'，保证每格最多入栈一次。直接修改 grid 省去 visited 数组。
        时间 O(mn)，空间 O(mn)（栈的最坏情况）。
        """
        m, n = len(grid), len(grid[0])
        count = 0
        for i in range(m):
            for j in range(n):
                if grid[i][j] != "1":
                    continue
                count += 1
                grid[i][j] = "0"
                stack = [(i, j)]
                while stack:
                    r, c = stack.pop()
                    for nr, nc in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
                        if 0 <= nr < m and 0 <= nc < n and grid[nr][nc] == "1":
                            grid[nr][nc] = "0"
                            stack.append((nr, nc))
        return count


def count_union_find(grid: List[List[str]]) -> int:
    """并查集解法（只用于对拍）：每块陆地与右、下邻居合并，最后数根的个数。"""
    m, n = len(grid), len(grid[0])
    parent = list(range(m * n))

    def find(x: int) -> int:
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for i in range(m):
        for j in range(n):
            if grid[i][j] != "1":
                continue
            for ni, nj in ((i + 1, j), (i, j + 1)):
                if ni < m and nj < n and grid[ni][nj] == "1":
                    parent[find(i * n + j)] = find(ni * n + nj)
    return sum(1 for i in range(m) for j in range(n) if grid[i][j] == "1" and find(i * n + j) == i * n + j)


if __name__ == "__main__":
    test_cases = [
        ([["1", "1", "1", "1", "0"], ["1", "1", "0", "1", "0"], ["1", "1", "0", "0", "0"], ["0", "0", "0", "0", "0"]], 1),
        ([["1", "1", "0", "0", "0"], ["1", "1", "0", "0", "0"], ["0", "0", "1", "0", "0"], ["0", "0", "0", "1", "1"]], 3),
        ([["0"]], 0),
        ([["1"]], 1),
        ([["1", "0", "1"], ["0", "1", "0"], ["1", "0", "1"]], 5),  # 对角线不算相连
        ([["1", "1", "1"], ["1", "0", "1"], ["1", "1", "1"]], 1),  # 环形岛
    ]
    solution = Solution()
    failed = 0
    for i, (grid, expected) in enumerate(test_cases, 1):
        result = solution.numIslands([row[:] for row in grid])
        ok = result == expected
        failed += not ok
        print(f"测试用例 {i}: {'PASS' if ok else 'FAIL'} ({len(grid)}x{len(grid[0])}, got={result}, expected={expected})")

    # 极端规模：300×300 全陆地，递归写法会爆栈
    big = [["1"] * 300 for _ in range(300)]
    ok = solution.numIslands(big) == 1
    failed += not ok
    print(f"测试用例 {len(test_cases) + 1}: {'PASS' if ok else 'FAIL'} (300x300 全陆地)")

    random.seed(200)
    mismatches = 0
    for _ in range(1000):
        m, n = random.randint(1, 15), random.randint(1, 15)
        p = random.random()
        grid = [["1" if random.random() < p else "0" for _ in range(n)] for _ in range(m)]
        if solution.numIslands([row[:] for row in grid]) != count_union_find(grid):
            mismatches += 1
    failed += mismatches > 0
    print(f"测试用例 {len(test_cases) + 2}: {'PASS' if mismatches == 0 else 'FAIL'} (1000 个随机网格与并查集对拍，不一致 {mismatches} 个)")
    # LeetCode 的运行器也会执行这段自测，通过时不能调用 sys.exit，否则判题程序会被提前结束
    if failed:
        sys.exit(1)
