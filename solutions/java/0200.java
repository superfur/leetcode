class Solution {
    private static final int[][] DIRS = {{-1, 0}, {1, 0}, {0, -1}, {0, 1}};

    /**
     * 200. 岛屿数量
     * 洪水填充：逐格扫描，遇到 '1' 说明碰到一座新岛，计数 +1，
     * 然后从它出发把上下左右连通的 '1' 全部改成 '0'（"淹掉"整座岛），之后不会再被重复计数。
     * 网格最大 300×300，全是陆地时递归 DFS 深度可达 9 万层，所以用显式栈代替递归。
     * 入栈时就置 '0'，保证每格最多入栈一次。直接修改 grid 省去 visited 数组。
     * 时间 O(mn)，空间 O(mn)（栈的最坏情况）。
     */
    public int numIslands(char[][] grid) {
        int m = grid.length;
        int n = grid[0].length;
        int count = 0;
        int[] stack = new int[m * n]; // 每格最多入栈一次，定长数组当栈；坐标压成 r*n+c
        for (int i = 0; i < m; i++) {
            for (int j = 0; j < n; j++) {
                if (grid[i][j] != '1') {
                    continue;
                }
                count++;
                grid[i][j] = '0';
                int top = 0;
                stack[top++] = i * n + j;
                while (top > 0) {
                    int cell = stack[--top];
                    int r = cell / n;
                    int c = cell % n;
                    for (int[] d : DIRS) {
                        int nr = r + d[0];
                        int nc = c + d[1];
                        if (nr >= 0 && nr < m && nc >= 0 && nc < n && grid[nr][nc] == '1') {
                            grid[nr][nc] = '0';
                            stack[top++] = nr * n + nc;
                        }
                    }
                }
            }
        }
        return count;
    }
}
