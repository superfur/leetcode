impl Solution {
    /// 200. 岛屿数量
    /// 洪水填充：逐格扫描，遇到 '1' 说明碰到一座新岛，计数 +1，
    /// 然后从它出发把上下左右连通的 '1' 全部改成 '0'（"淹掉"整座岛），之后不会再被重复计数。
    /// 网格最大 300×300，全是陆地时递归 DFS 深度可达 9 万层，所以用显式栈代替递归。
    /// 入栈时就置 '0'，保证每格最多入栈一次。grid 按值传入，直接修改省去 visited 数组。
    /// 时间 O(mn)，空间 O(mn)（栈的最坏情况）。
    pub fn num_islands(mut grid: Vec<Vec<char>>) -> i32 {
        let (m, n) = (grid.len(), grid[0].len());
        let mut count = 0;
        let mut stack: Vec<(usize, usize)> = Vec::new();
        for i in 0..m {
            for j in 0..n {
                if grid[i][j] != '1' {
                    continue;
                }
                count += 1;
                grid[i][j] = '0';
                stack.push((i, j));
                while let Some((r, c)) = stack.pop() {
                    // 用 wrapping_sub 让 0 - 1 变成 usize::MAX，统一由 < m / < n 判越界
                    let neighbors = [
                        (r.wrapping_sub(1), c),
                        (r + 1, c),
                        (r, c.wrapping_sub(1)),
                        (r, c + 1),
                    ];
                    for (nr, nc) in neighbors {
                        if nr < m && nc < n && grid[nr][nc] == '1' {
                            grid[nr][nc] = '0';
                            stack.push((nr, nc));
                        }
                    }
                }
            }
        }
        count
    }
}
