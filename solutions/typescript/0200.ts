/**
 * 200. 岛屿数量
 * 洪水填充：逐格扫描，遇到 '1' 说明碰到一座新岛，计数 +1，
 * 然后从它出发把上下左右连通的 '1' 全部改成 '0'（"淹掉"整座岛），之后不会再被重复计数。
 * 网格最大 300×300，全是陆地时递归 DFS 深度可达 9 万层，所以用显式栈代替递归。
 * 入栈时就置 '0'，保证每格最多入栈一次。直接修改 grid 省去 visited 数组。
 * 时间 O(mn)，空间 O(mn)（栈的最坏情况）。
 */
function numIslands(grid: string[][]): number {
    const m = grid.length;
    const n = grid[0].length;
    const dirs = [[-1, 0], [1, 0], [0, -1], [0, 1]];
    let count = 0;
    for (let i = 0; i < m; i++) {
        for (let j = 0; j < n; j++) {
            if (grid[i][j] !== '1') continue;
            count++;
            grid[i][j] = '0';
            const stack: number[] = [i * n + j]; // 坐标压成一个整数，省去小数组分配
            while (stack.length > 0) {
                const cell = stack.pop()!;
                const r = Math.floor(cell / n);
                const c = cell % n;
                for (const [dr, dc] of dirs) {
                    const nr = r + dr;
                    const nc = c + dc;
                    if (nr >= 0 && nr < m && nc >= 0 && nc < n && grid[nr][nc] === '1') {
                        grid[nr][nc] = '0';
                        stack.push(nr * n + nc);
                    }
                }
            }
        }
    }
    return count;
}

export default numIslands;
